"""Build five text/chart-only slides from current lab artifacts; no VF images."""
import csv
import json
import textwrap
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

ROOT = Path(__file__).resolve().parents[1]


def metric(doc, lot, rule, key):
    return next(e for e in doc if e["lot"] == lot)["evidence"]["rules"][rule]["evidence"][key]


def main():
    ket_qua = ROOT / "ket-qua"
    diag = json.loads((ket_qua / "diagnosis.json").read_text(encoding="utf-8"))
    audit = list(csv.DictReader((ket_qua / "audit_log.csv").open(encoding="utf-8-sig")))
    qc = list(csv.DictReader((ket_qua / "qc.csv").open(encoding="utf-8-sig")))
    before = json.loads((ket_qua / "batch_report.json").read_text(encoding="utf-8"))
    after = json.loads((ket_qua / "batch_report_sau_sua.json").read_text(encoding="utf-8"))

    opened_rows = [r for r in audit if r["opened"] == "Y"]
    opened = len(opened_rows)
    by_lot = Counter(r["lot"] for r in opened_rows)
    by_rev = Counter(r["reviewer"] for r in opened_rows)

    qc_counts = Counter(r["lot"] for r in qc)
    qc_e6 = Counter(r["lot"] for r in qc if r["code"] == "E6" and r["level"] in ("chinh", "nang"))
    qc_main = Counter(r["lot"] for r in qc if r["level"] in ("chinh", "nang"))

    lo4_after = f"{metric(after, 'lo4', 'batch_rule_size', 'inside_table_share_car'):.1%}".replace(".", ",")
    lo6_before = f"{metric(before, 'lo6', 'batch_rule_base', 'median_base_minus_ground_car'):.3f}".replace(".", ",")
    lo6_after = f"{metric(after, 'lo6', 'batch_rule_base', 'median_base_minus_ground_car'):.3f}".replace(".", ",")

    rev_summary = ", ".join(f"{k}={by_rev[k]}" for k in sorted(by_rev))
    lot_summary = ", ".join(f"{lot}={by_lot[lot]}" for lot in ("lo1", "lo2", "lo3", "lo4", "lo5", "lo6"))
    e6_summary = ", ".join(f"{lot}: {qc_e6[lot]}/{qc_counts[lot]}" for lot in ("lo1", "lo2", "lo3", "lo4", "lo5", "lo6"))

    slides = [
        (
            "01 / Lô hỏng và kết quả sửa",
            [
                "Lo4 · L-SIZE (Car): 3 mẫu mở ở vòng 2 đều bị co nhỏ hơn thân xe thật trên LiDAR và camera; trước sửa 0/135 box nằm trọn Bảng 4.3.",
                f"Phép sửa lo4: nhân dài/rộng/cao thêm 1,16 giữ nguyên tâm cho 135 Car. Tỷ lệ lọt Bảng 4.3 tăng từ 0,0% lên {lo4_after}; 2 box kiểm chéo (s03f52:p31, s04f27:p2) ôm khít mái và đáy hơn.",
                "Lo6 · L-Z (Car): 3 mẫu Car đều bị nhấc cao khỏi mặt đất rõ rệt. Nhóm hạ dz = -0,50 m cho riêng 128 Car, chưa đụng Cyclist/Pedestrian.",
                f"Chỉ số median (đáy − ground) của Car lo6 giảm từ {lo6_before} m xuống {lo6_after} m; 2 box xác minh độc lập (s05f41:p7, s04f47:p5) bám sát mặt đường.",
                "Tổng cờ tự động trên 6 lô giảm từ 516 xuống 407 sau khi áp dụng 2 phép sửa trên.",
            ],
        ),
        (
            "02 / Ngân sách mở box và cách kiểm",
            [
                f"Đã dùng {opened}/40 lượt soi (còn dư {40 - opened} lượt): 10 lượt ở T1 (frame s03f21 của lo1), 18 lượt vòng 2 chọn sửa và 4 lượt vòng 3 xác minh trên box khác.",
                f"Phân bổ theo lô: {lot_summary}.",
                f"Phân bổ theo mã vai: {rev_summary}; thực hiện luân phiên 3 vòng theo bảng phân công của nhóm.",
                f"T6 QC tách khỏi ngân sách 40 lượt: rút {len(qc)} box theo seed \"11\" (lo1–lo6 lần lượt 10, 10, 10, 9, 12, 9), mỗi dòng giữ nguyên mã băm lot_sha256 của tệp cuối.",
                "T1 dùng frame s03f21 (PointPillars Day 14 ra 31 box), quy đổi hệ trục Day 24 v1 về KITTI để đo 3 mốc công sửa: 0,5 / 6,8 / 7,3.",
            ],
        ),
        (
            "03 / Script cảnh báo đúng và nhầm chỗ nào",
            [
                "Cảnh báo đúng: batch_rule_size bắt trúng L-SIZE Car lo4 (median 3,540/1,486/1,274 m); batch_rule_base bắt trúng L-Z Car lo6 (lệch ground +0,518 m).",
                "Cảnh báo nhầm · L-Z ở lo1 (Cyclist) và lo5 (Pedestrian): mở 3 mẫu mỗi lô thấy box bao thân cây/bụi cây. Dịch z cả class theo cờ máy sẽ làm hỏng các vật thật.",
                "Cảnh báo nhầm · L-XY ở lo2 (Car): vector lệch tâm điểm 0,465 m chủ yếu do LiDAR chỉ bắt được mặt nhìn thấy của xe, mở 3 mẫu đều là xe thật đặt ổn.",
                "Tín hiệu chưa đủ kết luận · L-YAW ở lo3 (41,2% Cyclist lệch >135° so với Car gần nhất): mở mẫu thấy lẫn box cây (s03f45:p3), không có căn cứ xoay cả class.",
                "Điểm script bỏ sót: chỉ đo tự động E2, E3, E6 (<5 điểm); không bắt được E6 dạng cây có hàng trăm điểm và không đo được E5 bỏ sót vật thể.",
            ],
        ),
        (
            "04 / Quyết định, nguyên nhân gốc và điều bỏ sót",
            [
                "Phán quyết chốt: Rework cho lo1, lo4, lo5, lo6 (nguyên nhân model); Hold cho lo2, lo3 (nguyên nhân quy trình). Không lô nào đủ sạch để Release.",
                f"Tỷ lệ E6 mức chính trong QC vẫn cao ở cả 6 lô ({e6_summary}). Lo2 và lo3 được script gợi ý Release nhưng nhóm giữ Hold vì tổng lỗi chính đều đạt 5/10 (50%) và còn điểm nghi vấn taxonomy Bus/che khuất.",
                "Điều nhóm bỏ sót khi sửa: ở lo6 nhóm mới hạ z cho Car nên khi rút QC phát hiện 3/9 mẫu là Cyclist thật vẫn lơ lửng 0,333–0,549 m (s01f43:p23, s01f56:p9, s02f34:p28).",
                "Quyết định đổi sau khi mở box: P1 và P2 bỏ ý định hạ z ở lo1/lo5 sau khi thấy 3/3 mẫu là cây; P3 giữ Hold lo3 thay vì xoay yaw; P4 không giữ Release cho lo2/lo3; P5 giữ lo4 ở Rework dù chỉ số kích thước đã đẹp.",
            ],
        ),
        (
            "05 / Bài học về việc tin kết quả của model",
            [
                "Nhiều điểm LiDAR trong box không đồng nghĩa là vật thật: box s01f29:p37 (lo1) có tới 434 điểm nhưng nhìn camera là bụi cây, qua mặt hoàn toàn luật lọc <5 điểm.",
                "Số cờ tự động giảm (516 → 407) chỉ chứng minh phép sửa khớp tiêu chí hình học đã chọn, không đủ điều kiện để kết luận lô sạch và Release.",
                "Phải tách rạch ròi lỗi hệ thống của cả lô (sửa được bằng tham số như L-SIZE lo4, L-Z Car lo6) với lỗi nền của model (box ma E6 trên cây rải khắp 6 lô).",
                "Mọi quy tắc lọc hay sửa hàng loạt đều phải kiểm chéo trên ít nhất 2 box độc lập sau sửa và đối chiếu camera; thấy dấu hiệu bất định thì chọn Hold/Rework thay vì đoán.",
            ],
        ),
    ]

    plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
    with PdfPages(ket_qua / "present.pdf") as pdf:
        for title, bullets in slides:
            fig = plt.figure(figsize=(16, 9), facecolor="#f4f7fb")
            fig.text(0.055, 0.91, title, fontsize=27, weight="bold", color="#16324f")
            fig.text(0.055, 0.855, "NHÓM 11 · LỚP L2 · DAY 25 BATCH AUDIT", fontsize=12, color="#526579")
            y = 0.76
            for bullet in bullets:
                wrapped = textwrap.fill(bullet, width=88)
                fig.text(0.06, y, "•", fontsize=20, color="#087f8c", va="top")
                fig.text(0.085, y, wrapped, fontsize=18.5, color="#172b3a", va="top", linespacing=1.45)
                y -= 0.052 * len(wrapped.splitlines()) + 0.036
            fig.text(
                0.055,
                0.035,
                "Nguồn số liệu: audit_log.csv · fix_log.csv · qc.csv · batch_report*.json · diagnosis.json",
                fontsize=11,
                color="#526579",
            )
            pdf.savefig(fig)
            plt.close(fig)
    print(ket_qua / "present.pdf")


if __name__ == "__main__":
    main()
