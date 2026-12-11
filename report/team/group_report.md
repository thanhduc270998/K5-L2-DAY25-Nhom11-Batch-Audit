# Báo cáo nhóm · Day 25 · Nhóm 11

- **Mã nhóm:** Nhóm 11 · **Lớp:** L2
- **Thành viên và phân công luân phiên 3 vòng:** xem chi tiết tại [TEAM.md](../../TEAM.md) (`P1` Phạm Đức Việt, `P2` Nguyễn Phương Nga, `P3` Trương Thành Đức, `P4` Trần Trọng Hoàng Vũ, `P5` Nguyễn Thái Đức).

## 1. Tóm tắt kết quả theo chặng

- **T1 (Đo mốc đối chiếu pre-label):** Nhóm chạy lại PointPillars Day 14 trên frame `s03f21` (ra 31 box), đồng bộ hệ trục snapshot Day 24 v1 (`r2_L4_K2.csv`, 16 box) về KITTI và rà 10 box đầu theo `pp_id` (giữ 9, xoay `yaw +π` cho `pp_id=1`). Công sửa `pre-label → Day 24 v1` là `6,8` so với `16,0` khi vẽ tay từ đầu (tiết kiệm `57,5%`). Xem [prelabel_report.md](../../ket-qua/prelabel_report.md).
- **T2–T3 (Kế hoạch & Script đo cả lô):** Khóa giả thuyết bác bỏ được và chia ngân sách 40 lượt trong [audit_plan.md](../../ket-qua/audit_plan.md). Script [batch_checks.py](../../src/batch_checks.py) mở rộng thêm `batch_rule_base`, `batch_rule_size`, `batch_rule_xy`, `batch_rule_yaw` và `batch_rule_box_warning_rates`, cho ra `516` cờ trước sửa ([batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv)) và `407` cờ sau sửa ([batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)).
- **T4 (Mở box, sửa và xác minh):** Tổng lượt mở `opened=Y` là **32/40** (còn dư 8 lượt), gồm 10 lượt T1, 18 lượt vòng 2 (3 mẫu/lô) và 4 lượt vòng 3 xác minh chéo trên box độc lập ([audit_log.csv](../../ket-qua/audit_log.csv)). Nhóm chỉ giữ 2 phép sửa hàng loạt có bằng chứng rõ trên mẫu ảnh và kiểm chéo thành công: `lo4` (`Car`, scale `1,16`) và `lo6` (`Car`, `dz = -0,50 m`), ghi chi tiết trong [fix_log.csv](../../ket-qua/fix_log.csv).
- **T5–T6 (Báo cáo lỗi model, phiếu lỗi & QC):** Tổng hợp phân bố cờ theo class × khoảng cách và đối chiếu Day 24 trong [model_defect_report.md](../../ket-qua/model_defect_report.md), kèm 3 phiếu lỗi [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md). Rút mẫu QC 60 box bằng `random.seed("11")` trên tệp cuối ([qc.csv](../../ket-qua/qc.csv)), chốt phán quyết ở [decision.md](../../ket-qua/decision.md) và [diagnosis.json](../../ket-qua/diagnosis.json).

## 2. Bảng tổng hợp 6 batch

| Batch | Cờ script ban đầu | Chẩn đoán lỗi cả lô | Phép sửa giữ lại | Kết quả QC (lỗi chính / `n`) | Quyết định | Nguyên nhân gốc |
| --- | --- | --- | --- | --- | --- | --- |
| `lo1` | `L-Z` (Cyclist) | `L-NONE` (cờ do box cây gây nhiễu) | Không sửa | 4/10 (E6 4/10) | **Rework** | `model` |
| `lo2` | `L-XY` (Car) | `L-NONE` (lệch điểm do LiDAR quét một phía) | Không sửa | 5/10 (E6 3/10, E3 2/10) | **Hold** | `quy trình` |
| `lo3` | `L-YAW` (Cyclist) | `L-NONE` (chưa đủ căn cứ xoay, lẫn box cây) | Không sửa | 5/10 (E6 3/10, E4 2/10) | **Hold** | `quy trình` |
| `lo4` | `L-SIZE`, `L-Z` | `L-SIZE` (`Car`, 0/135 trong Bảng 4.3) | `lo4_fixed.json`: nhân `l/w/h` `1,16` giữ tâm cho 135 `Car` (`0% → 52,6%`) | 6/9 (E6 4/9, E2 1/9, E7 1/9; thêm 1 E3 nhẹ) | **Rework** | `model` |
| `lo5` | `L-Z`, `L-SIZE` (Pedestrian) | `L-NONE` (3/3 mẫu vòng 2 là thân cây) | Không sửa | 6/12 (E6 4/12, E2 1/12, E7 1/12) | **Rework** | `model` |
| `lo6` | `L-Z`, `L-YAW` | `L-Z` (`Car`, lệch ground `+0,518 m`) | `lo6_fixed.json`: hạ `dz = -0,50 m` cho 128 `Car` (`0,518 → 0,018 m`) | 7/9 (E6 4/9, E2 trên Cyclist 3/9) | **Rework** | `model` |

## 3. Dẫn chứng trong thư mục bài nộp

Toàn bộ dữ liệu và tài liệu bằng chứng được đặt tại [ket-qua/](../../ket-qua/):
- Kế hoạch và ghi chú: [audit_plan.md](../../ket-qua/audit_plan.md), [prelabel_report.md](../../ket-qua/prelabel_report.md), [script_note.md](../../ket-qua/script_note.md)
- Nhật ký và tệp sửa: [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv), [lo4_fixed.json](../../ket-qua/lo4_fixed.json), [lo6_fixed.json](../../ket-qua/lo6_fixed.json)
- Báo cáo script và lỗi model: [batch_report.json](../../ket-qua/batch_report.json), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [flags.csv](../../ket-qua/flags.csv), [model_defect_report.md](../../ket-qua/model_defect_report.md), [tickets/](../../ket-qua/tickets/)
- QC, quyết định và slide: [qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json), [present.pdf](../../ket-qua/present.pdf)

## 4. Điểm nhóm bỏ sót và bài học sau rà soát

1. **Chưa mở rộng kiểm `Cyclist` trước khi sửa `lo6`:** Ở vòng 2, nhóm chỉ mở 3 mẫu `Car` ở `lo6` nên giới hạn phép hạ `dz = -0,50 m` cho riêng `Car`. Đến khi rút QC mới thấy 3/9 mẫu là `Cyclist` thật (`s01f43:p23`, `s01f56:p9`, `s02f34:p28`) vẫn lơ lửng `0,333–0,549 m`. Đây là bài học quan trọng: khi một lô báo `L-Z` trên nhiều class cùng lúc (`Car` và `Cyclist`), nên dành thêm lượt soi từ ngân sách dự phòng (vốn còn dư 8 lượt) để kiểm luôn class thứ hai trước khi chốt sửa.
2. **Đánh giá thấp mật độ điểm của box ma trên cây:** Luật `rule_points` chỉ lọc `< 5` điểm, nhưng nhiều box cây trong dữ liệu có hàng trăm điểm (`lo1` `s01f29:p37` có 434 điểm). Nhờ mở ảnh camera sớm, nhóm tránh được việc dịch `z` nhầm ở `lo1` và `lo5`, đồng thời không để số cờ giảm ở `lo4`/`lo6` đánh lừa dẫn đến `Release` vội.
3. **Giữ kỷ luật với `Hold` ở `lo2` và `lo3`:** Dù `qc_sample.py summary` gợi ý `Release` vì `E6` dừng đúng 30% (`3/10`), việc tổng lỗi chính lên tới 50% cùng các trường hợp chưa ngã ngũ (`Bus` dài 6,35 m ở `lo2`, nhầm `E4` và che khuất ở `lo3`) khiến nhóm kiên quyết giữ `Hold` thay vì thả lô.
