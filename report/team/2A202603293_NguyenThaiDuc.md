# Báo cáo cá nhân - Nguyễn Thái Đức

MSSV: 2A202603293 | Nhóm 11 - L2 | Vai trò: P5

### Công việc trong nhóm
Mình phụ trách canh thời gian từng chặng, nhắc mọi người đổi vòng đúng lượt, soát cấu trúc tên tệp bằng `labkit` và dựng 5 slide báo cáo (`ket-qua/present.pdf` qua `src/build_presentation.py`). Ở T1 nhóm cũng dùng file cấu hình PointPillars Day 14 của mình (`d14_2A202603293/best_config.json`) để chạy lại pre-label cho frame s03f21 ra 31 box.

### Tóm tắt các lô mình làm
- Vòng 1 (lo6): Xem bảng thống kê thấy lo6 nổi bật nhất vụ lệch độ cao L-Z, cả Car (+0.518m so với ground, 30/32 box vùng dưới 15m bị gắn cờ) lẫn Cyclist (+0.555m) đều cao bất thường. Mình chuyển thông tin cho Việt (P1) sang vòng 2 mở kiểm view bên.
- Vòng 2 (lo5): Script báo cả L-Z lẫn L-SIZE cho 10 box Pedestrian của lo5. Mình mở lần lượt 3 mẫu s01f40:p29, s01f18:p21 và s02f33:p18 thì cả 3 đều là khung bao thân cây ven đường chứ không có người đi bộ nào. Cờ này bị nhiễu hoàn toàn bởi cây nên mình dừng, không sửa hàng loạt lo5.
- Vòng 3 (lo4): Sau khi Vũ (P4) nhân kích thước Car lên 1.16, mình mở 2 box độc lập là s03f52:p31 và s04f27:p2 để kiểm chéo. Cả hai xe sau sửa đều khớp phần nóc và đáy tốt hơn hẳn bản gốc nên mình xác nhận giữ `lo4_fixed.json`.
- QC (lo4): Mình chấm 9 box QC của lo4. Tuy kích thước Car đỡ hơn nhiều nhưng vẫn gặp tới 4 box ma trên cây và vỉa hè (s02f27:p23, s03f52:p5, s03f52:p8, s03f52:p36), 1 box Car bị cao 0.338m (s02f06:p27) và 1 box Car s04f27:p1 lúc nhìn qua tưởng ổn nhưng zoom kỹ BEV với cam05/06 thấy hộp bị lùi ra sau xe, hở đầu xe ra ngoài hơn 0.3m (E7).

Điểm khiến mình bất ngờ nhất: lúc xác minh vòng 3 ở lo4 xong thấy tỷ lệ trong Bảng 4.3 tăng từ 0% lên 52.6% và hai xe kiểm chéo đều đẹp, mình đã tưởng lo4 xong xuôi và chuẩn bị Release được. Đến lúc chấm đủ 9 box QC của lo4 mới thấy lỗi box ma vẫn dày đặc nên phải chuyển sang Rework. Mình đưa luôn ý này vào slide 5 của nhóm.

### Exit ticket

1. Lỗi cả lô và lỗi một box khác nhau ở chỗ lỗi một box chỉ xảy ra đơn lẻ tại từng khung cụ thể (như box s04f27:p1 ở lo4 bị lùi tâm về sau đầu xe - mã E7, hay s01f40:p29 ở lo5 nhận nhầm thân cây thành Pedestrian - mã E6). Còn lỗi cả lô lặp đều trên cả một class theo cùng một quy luật và đo được bằng số liệu thống kê. Ví dụ ở lo6, mã L-Z xảy ra trên 128 box Car với trung vị đáy là -1.230m (cao hơn mốc VF 0.510m và cao hơn mặt đất 0.518m, gấp hơn 3 lần các lô còn lại); người khác chỉ cần xem `batch_report.json` và mở view bên vài box Car của lo6 là kiểm lại được ngay.

2. Để quyết định giữ hay hoàn tác một phép sửa, cần kiểm chứng đồng thời hai mặt: chỉ số của toàn class sau khi chạy lại script phải cải thiện rõ, và khi mở kiểm chéo trên ít nhất 2 box khác với các mẫu ban đầu thì khung box phải ôm vật thật chuẩn hơn. Như ở lo4, sau khi scale 1.16 cho Car thì tỷ lệ lọt Bảng 4.3 tăng từ 0% lên 52.6%, cộng thêm hai mẫu độc lập s03f52:p31 và s04f27:p2 mình kiểm ở vòng 3 đều khớp mái và đáy tốt hơn nên nhóm giữ bản sửa. Nếu số liệu tụt hoặc mở hai box kiểm chéo thấy tệ đi thì hoàn tác ngay.

3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC (dưới mức tối thiểu 8 box/lô) thì nhóm vẫn kiểm đủ 7 box đó, chọn Hold và giữ Hold đến lúc nộp. Cần ghi lý do thiếu box vào trường `qc_shortfall` trong `ket-qua/diagnosis.json`, đồng thời ghi rõ số box thực tế và seed rút mẫu ở `ket-qua/decision.md`.
