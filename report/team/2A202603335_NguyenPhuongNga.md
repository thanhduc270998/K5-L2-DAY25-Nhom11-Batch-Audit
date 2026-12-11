# Báo cáo cá nhân

Họ tên: Nguyễn Phương Nga
MSSV: 2A202603335
Mã vai: P2 - Nhóm 11 (L2)

### Phần việc đã làm
Em phụ trách viết thêm các luật đo cả lô trong `src/batch_checks.py`, ghi lại ưu nhược điểm của script ở `ket-qua/script_note.md`, chạy `scripts/fix_lot.py` tạo file sửa và đối chiếu `batch_report.json` trước và sau sửa. Ngoài ra em cũng tham gia đầy đủ 3 vòng luân phiên và chấm QC cho lo6.

### Ghi chép theo từng vòng

| Vòng / Lô | Việc làm & quan sát thực tế | Kết luận |
| --- | --- | --- |
| T1 (s03f21) | Hỗ trợ kiểm lại phép quy đổi trục từ bản Day 24 v1 sang hệ KITTI; nếu quên xoay trục thì lệnh cost báo xóa hết 31 box và thêm 16 box (công 25.3), đổi trục đúng mới ra 6.8 | Luôn kiểm tra hệ trục trước khi đặt ngưỡng đo |
| Vòng 1 (lo3) | Đọc báo cáo thấy `batch_rule_yaw` nổ cờ trên lo3: 7/17 Cyclist (41.2%) có góc lệch hơn 135 độ so với Car trong bán kính 8m, các luật khác bình thường | Ghi chú cho P3 vòng 2 mở camera xem hướng thật |
| Vòng 2 (lo1, lo2) | Mở 3 Cyclist của lo1 (s01f29:p37, s03f49:p21, s05f39:p23) thì cả 3 đều là bụi cây, riêng p37 có tới 434 điểm. Mở 3 Car của lo2 (s03f33:p4, s01f05:p14, s01f44:p20) đều là xe thật đặt đúng chỗ, chỉ là LiDAR quét một mặt nên tâm điểm lệch | Bác bỏ cả L-Z của lo1 và L-XY của lo2, không sửa file |
| Vòng 3 (lo6) | Xác minh 2 box độc lập sau khi P1 hạ dz = -0.50m cho Car lo6: s05f41:p7 (đáy -1.671m, ground -1.738m) và s04f47:p5 (đáy -1.788m, ground -1.778m), đều bám sát đường | Đồng ý giữ `lo6_fixed.json` cho Car |
| QC (lo6) | Chấm 9 box của lo6 thì thấy 3 Cyclist thật (s01f43:p23, s01f56:p9, s02f34:p28) vẫn cao hơn mặt đất 0.33m - 0.55m, cộng thêm 4 box E6 (có box s01f43:p4 bị xe xanh che trên cam05/06 nên em note cần rà lại) | Đẩy lo6 sang Rework |

### Một vài nhận xét cá nhân
Lúc viết `batch_rule_xy`, em đã cố tình lấy norm của vector trung vị `(dx, dy)` thay vì lấy trung vị khoảng cách để tránh cảnh báo nhầm, nhưng chạy trên lo2 vẫn bị nổ cờ 0.465m. Mở 3 mẫu xe lên nhìn BEV mới vỡ lẽ là do xe chạy/đậu tập trung theo hướng nên mặt LiDAR nhìn thấy đều lệch về một phía cảm biến. Thêm nữa là quy tắc `< 5 điểm` để lọc box ma gần như bó tay với cây cối vì bụi cây cho ra vài trăm điểm như thường.

### Trả lời Exit Ticket

1. Lỗi một box là sai hỏng cục bộ ở một khung riêng lẻ, ví dụ một box Cyclist ở lo2 (s01f44:p26) bị cắt ngắn còn 0.84m hay một box đặt nhầm vào cọc. Lỗi cả lô là sai lệch mang tính hệ thống lặp lại trên toàn bộ một class trong lô đó và tách hẳn khi so với 5 lô khác. Ví dụ ở lo4, mã L-SIZE ảnh hưởng toàn bộ 135 Car: tỷ lệ lọt trọn Bảng 4.3 là 0/135 (0%), trung vị dài/rộng/cao chỉ đạt 3.540 / 1.486 / 1.274m, trong khi các lô khác tỷ lệ này từ 50.8% đến 69.1%. Chỉ cần chạy lại `src/batch_checks.py` trên `data/lo4` là thấy ngay con số này.

2. Để quyết định giữ hay hoàn tác sau một phép sửa, em dựa vào 2 bằng chứng: chạy lại `batch_checks.py` xem chỉ số toàn class có tốt lên không, và mở ít nhất 2 box độc lập (không trùng với 3 box lúc vòng 2) để kiểm tra thực tế trên điểm LiDAR và camera. Ví dụ ở lo4, sau khi nhân 1.16 kích thước Car thì tỷ lệ trong Bảng 4.3 tăng từ 0% lên 52.6% và 2 box kiểm chéo s03f52:p31, s04f27:p2 đều ôm sát xe hơn nên nhóm giữ bản sửa; ở lo6 cũng tương tự khi em kiểm 2 box s05f41:p7 và s04f47:p5. Nếu số liệu tụt hoặc mở box kiểm chéo thấy lệch nặng hơn thì phải hoàn tác và bỏ file `_fixed.json`.

3. Trường hợp lô sau sửa chỉ còn 7 box đủ điều kiện QC thì không đủ ngưỡng 8 box/lô. Nhóm sẽ chấm hết cả 7 box đó, chọn Hold và giữ nguyên Hold cho tới lúc nộp bài. Lý do thiếu mẫu được điền vào trường `qc_shortfall` trong `ket-qua/diagnosis.json`, đồng thời ghi rõ số box thực tế và seed rút mẫu ở `ket-qua/decision.md` .
