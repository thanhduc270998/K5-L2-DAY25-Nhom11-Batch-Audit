# TEAM · Day 25

- Mã nhóm: 11
- Lớp: L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603265 | Phạm Đức Việt | P1 | Phụ trách hướng dẫn, kế hoạch, mã lỗi, luật quyết định và nguyên nhân gốc |
| 2A202603335 | Nguyễn Phương Nga | P2 | Phụ trách script `batch_checks.py` và `fix_lot.py` |
| 2A202603034 | Trương Thành Đức | P3 | Phụ trách nhật ký mở box/sửa, ngân sách, báo cáo lỗi model và phiếu lỗi |
| 2A202603261 | Trần Trọng Hoàng Vũ | P4 | Phụ trách QC, `qc.csv` và quyết định |
| 2A202603293 | Nguyễn Thái Đức | P5 | Nhắc giờ, điều phối đổi vòng, kiểm tra tên tệp và slide |

## Chia vòng

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Phạm Đức Việt |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Nguyễn Phương Nga |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Trương Thành Đức |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Trần Trọng Hoàng Vũ |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 · Nguyễn Thái Đức |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.

## Thực hiện thực tế

Người dùng nhận làm tập trung toàn bộ bài cho nhóm. Các bảng trên là phân công dự kiến, không phải xác nhận đã thực hiện. Trong phiên 11/12/2026, AI hỗ trợ code, xem ảnh/LiDAR và lập đánh giá tham chiếu; nhật ký ghi `reviewer=AI`, không gán cho P1–P5. Chưa đáp ứng luân phiên ba người/kiểm độc lập theo đề. Các thành viên cần đọc và xác nhận báo cáo cá nhân trước nộp.
