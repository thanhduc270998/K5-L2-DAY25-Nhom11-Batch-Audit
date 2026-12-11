# Báo cáo cá nhân - Trương Thành Đức

- MSSV: 2A202603034
- Nhóm 11 (L2) - Vai trò: P3

## Công việc thực hiện

Trong buổi làm mình giữ phần tổng hợp `audit_log.csv`, `fix_log.csv`, canh ngân sách 40 lượt mở box của cả nhóm, viết `model_defect_report.md` và lập 3 phiếu lỗi `TK-1`, `TK-2`, `TK-3`. Tổng số lượt mở chốt lại là 32/40 (tính đủ 10 lượt T1 trên s03f21 + 18 lượt vòng 2 + 4 lượt vòng 3 xác minh), còn dư 8 lượt.

Chi tiết các lô mình phụ trách qua 3 vòng và QC:
- Vòng 1 (lo4): Đọc `batch_report.json` thấy lo4 rõ nhất vụ kích thước Car bị co: 0/135 xe lọt Bảng 4.3, trung vị có 3.540 x 1.486 x 1.274m, cờ nổ ngay từ khoảng cách gần dưới 15m (25/28 box). Mình báo Vũ (P4) sang vòng 2 tập trung mở 3 Car của lo4 trước.
- Vòng 2 (lo3): Mở 3 Cyclist có cờ L-YAW là s01f33:p23, s03f14:p25 và s03f45:p3. Kiểm camera xong thì phát hiện p3 là cây ven đường (E6), còn hai mẫu xe hai bánh kia không bị quay ngược đồng loạt kiểu 180 độ nên mình không xoay cả class, giữ nguyên file gốc.
- Vòng 3 (lo1, lo2): Hai lô này vòng 2 đều bác bỏ cờ của script nên không phát sinh file sửa, mình rà lại log mở box và đối chiếu thống kê.
- QC (lo1): Mình chấm 10 box của lo1. Trong 10 mẫu có 6 xe thật khớp ổn, còn lại 4 mẫu đều là box ma đặt lên cây và bụi cây (s01f29:p10, s01f29:p16, s03f49:p23, s03f49:p24).

Một chỗ làm mình thay đổi suy nghĩ: trước lúc chấm QC, nhìn bảng `flags.csv` thấy sau khi sửa lo4 và lo6 tổng cờ giảm từ 516 xuống 407 nên mình tưởng hai lô đó sửa xong là Release được. Lúc gom đủ 60 dòng `qc.csv` để viết `TK-3` mới giật mình vì box ma trên cây (E6) dính tới 30% - 44% ở tất cả các lô, có những box như s01f29:p37 (lo1) lên tới 434 điểm mà camera lại là bụi cây. Nhìn mỗi số điểm LiDAR hay số cờ giảm là rất dễ đánh giá nhầm.

## Exit ticket

Câu 1: Lỗi cả lô khác lỗi một box ở phạm vi lặp và nguyên nhân. Lỗi một box xuất hiện rời rạc ở từng đối tượng cụ thể, ví dụ box s03f49:p23 ở lo1 nhận nhầm bụi cây thành Car (E6) hoặc một box bị lệch tâm riêng lẻ, không sửa đồng loạt bằng một tham số được. Lỗi cả lô thì lặp đồng bộ trên cả một class trong lô đó. Chẳng hạn lo4 dính mã L-SIZE trên toàn bộ 135 Car: 0/135 box đạt chuẩn Bảng 4.3 (median 3.540 / 1.486 / 1.274m) và 3/3 mẫu mở ở vòng 2 đều bị co nhỏ so với điểm mái và đầu xe; người khác chỉ cần xem `batch_report.json` và 3 dòng lo4 trong `audit_log.csv` là xác minh được.

Câu 2: Muốn biết nên giữ hay hoàn tác sau một phép sửa thì phải đối chiếu chỉ số trước/sau trên toàn class kết hợp với việc mở kiểm tra tối thiểu 2 box mới (khác hẳn mấy box đã dùng để ước lượng tham số sửa). Ví dụ ở lo6, phép sửa dz = -0.50m đưa median (base - ground) của Car từ 0.518m về 0.018m, và khi mở 2 box độc lập là s05f41:p7 với s04f47:p5 thì đáy box chỉ còn lệch ground lần lượt 0.067m và -0.010m nên nhóm giữ lại. Nếu chạy lại chỉ số xấu hơn hoặc 2 mẫu kiểm chéo bị lệch nặng hơn thì phải hoàn tác ngay.

Câu 3: Khi một lô sau sửa chỉ còn 7 box đủ điều kiện QC (ít hơn mức tối thiểu 8 box), nhóm vẫn chấm hết 7 box này rồi chọn quyết định Hold và giữ nguyên Hold tới lúc nộp. Cần ghi rõ lý do thiếu mẫu vào trường `qc_shortfall` trong `ket-qua/diagnosis.json`, còn trong `ket-qua/decision.md` ghi số mẫu thực tế đã kiểm kèm seed rút mẫu.
