"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0
MIN_BATCH_N = 10
BASE_SHIFT_M = 0.25
GROUND_SHIFT_M = 0.30
SIZE_IN_RANGE_MIN = 0.50
XY_SHIFT_M = 0.30
XY_SHIFT_SHARE = 0.50
YAW_REVERSED_DEG = 135.0
YAW_REVERSED_SHARE = 0.30


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """Detect a repeated vertical offset using both the VF reference and nearby LiDAR ground."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        values = [base(b) for b in lot if b["label"] == cls]
        if len(values) < MIN_BATCH_N:
            continue
        median = round(statistics.median(values), 3)
        evidence[f"median_base_{cls.lower()}"] = median
        evidence[f"n_{cls.lower()}"] = len(values)
        evidence[f"ref_{cls.lower()}"] = ref
        reference_delta = median - ref
        evidence[f"delta_ref_{cls.lower()}"] = round(reference_delta, 3)
        if abs(reference_delta) > BASE_SHIFT_M:
            flag = True
        ground_deltas = []
        for box in lot:
            if box["label"] != cls:
                continue
            ground = ctx.ground_z(box)
            if ground is not None:
                ground_deltas.append(base(box) - ground)
        if len(ground_deltas) >= MIN_BATCH_N:
            median_ground_delta = statistics.median(ground_deltas)
            evidence[f"median_base_minus_ground_{cls.lower()}"] = round(median_ground_delta, 3)
            evidence[f"n_ground_{cls.lower()}"] = len(ground_deltas)
            if abs(median_ground_delta) > GROUND_SHIFT_M:
                flag = True
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """Summarize class dimensions and the share fully inside Table 4.3."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        boxes = [b for b in lot if b["label"] == cls]
        if len(boxes) < MIN_BATCH_N:
            continue
        medians = {key: statistics.median(b[key] for b in boxes) for key in "lwh"}
        inside = sum(all(low <= b[key] <= high for key, (low, high) in zip("lwh", bounds))
                     for b in boxes)
        share = inside / len(boxes)
        prefix = cls.lower()
        evidence[f"n_{prefix}"] = len(boxes)
        evidence[f"median_l_{prefix}"] = round(medians["l"], 3)
        evidence[f"median_w_{prefix}"] = round(medians["w"], 3)
        evidence[f"median_h_{prefix}"] = round(medians["h"], 3)
        evidence[f"inside_table_share_{prefix}"] = round(share, 3)
        median_outside = any(not low <= medians[key] <= high
                             for key, (low, high) in zip("lwh", bounds))
        if median_outside or share < SIZE_IN_RANGE_MIN:
            flag = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """Flag a repeated box-center offset from the LiDAR points inside each box."""
    evidence, flag = {}, False
    for cls in SIZES:
        boxes = [b for b in lot if b["label"] == cls]
        offsets = []
        for box in boxes:
            points = ctx.points_in(box)
            if len(points) < 5:
                continue
            offsets.append((float(np.mean(points[:, 0]) - box["x"]),
                            float(np.mean(points[:, 1]) - box["y"])))
        if len(offsets) < MIN_BATCH_N:
            continue
        median_dx = statistics.median(dx for dx, _ in offsets)
        median_dy = statistics.median(dy for _, dy in offsets)
        shifted_share = sum(math.hypot(dx, dy) > XY_SHIFT_M for dx, dy in offsets) / len(offsets)
        prefix = cls.lower()
        evidence[f"n_points_{prefix}"] = len(offsets)
        evidence[f"median_points_dx_{prefix}"] = round(median_dx, 3)
        evidence[f"median_points_dy_{prefix}"] = round(median_dy, 3)
        evidence[f"norm_median_points_vector_{prefix}"] = round(math.hypot(median_dx, median_dy), 3)
        evidence[f"median_points_distance_{prefix}"] = round(statistics.median(
            math.hypot(dx, dy) for dx, dy in offsets), 3)
        evidence[f"share_offset_over_0_30_{prefix}"] = round(shifted_share, 3)
        if math.hypot(median_dx, median_dy) > XY_SHIFT_M and shifted_share >= XY_SHIFT_SHARE:
            flag = True
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Use reversed Cyclist-to-nearest-Car yaw as a camera-confirmation signal only."""
    cyclists = [b for b in lot if b["label"] == "Cyclist"]
    diffs = []
    for cyclist in cyclists:
        cars = [b for b in ctx.neighbors(cyclist, 8.0) if b["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda b: math.hypot(b["x"] - cyclist["x"], b["y"] - cyclist["y"]))
        diffs.append(abs((cyclist["yaw"] - nearest["yaw"] + math.pi) % math.tau - math.pi))
    evidence = {"cyclist_with_car_within_8m": len(diffs)}
    if len(diffs) < 5:
        return {"flag": False, "type": "L-NONE", "evidence": evidence}
    share = sum(diff > math.radians(YAW_REVERSED_DEG) for diff in diffs) / len(diffs)
    evidence["reversed_cyclist_share"] = round(share, 3)
    evidence["reversed_threshold_deg"] = YAW_REVERSED_DEG
    evidence["needs_camera_confirmation"] = True
    flag = share > YAW_REVERSED_SHARE
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def batch_rule_box_warning_rates(lot, ctx):
    """Report per-class E-code rates; these are triage signals, not batch verdicts by themselves."""
    measured_codes = ("E2", "E3", "E6")
    evidence = {"measured_codes": list(measured_codes),
                "unmeasured_codes": ["E1", "E4", "E5", "E7", "E8"]}
    for cls in SIZES:
        boxes = [b for b in lot if b["label"] == cls]
        if not boxes:
            continue
        counts = Counter(code for box in boxes for rule in (rule_base, rule_size, rule_points)
                         for code in rule(box, ctx))
        evidence[f"n_{cls.lower()}"] = len(boxes)
        for code in (f"E{i}" for i in range(1, 9)):
            measured = code in measured_codes
            evidence[f"{code.lower()}_count_{cls.lower()}"] = counts[code] if measured else None
            evidence[f"{code.lower()}_share_{cls.lower()}"] = round(counts[code] / len(boxes), 3) if measured else None
    return {"flag": False, "type": "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        rule_results = {}
        flagged_types = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                flagged_types.append(result["type"])
            rule_results[rule_name] = result
        # Keep each candidate, without claiming an arbitrary primary diagnosis.
        candidates = [(rule_name, result) for rule_name, result in rule_results.items() if result["flag"]]
        if not candidates:
            report.append({"lot": name, "flag": False, "type": "L-NONE",
                           "evidence": {"status": "screening_only", "flagged_types": [], "rules": rule_results}})
        for rule_name, result in candidates:
            report.append({"lot": name, "flag": True, "type": result["type"],
                           "evidence": {**result["evidence"], "status": "screening_only",
                                        "rule": rule_name, "flagged_types": sorted(set(flagged_types)),
                                        "rules": rule_results}})
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
