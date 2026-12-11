# Báo cáo cá nhân - Trần Trọng Hoàng Vũ (2A202603261)

Nhóm: 11 (L2)
Mã vai: P4 - Phụ trách rút mẫu QC (`qc.csv`), tổng hợp kết quả và viết `decision.md`.

## Phần việc đã tham gia

Ở phần T1 em có theo dõi kết quả đo mốc trên frame s03f21 cùng nhóm (pre-label giảm được 57.5% công so với vẽ tay nhưng vẫn có lỗi xoay ngược đầu ở pp_id=1), từ đó rút kinh nghiệm lúc làm QC không tin mù vào khung dự đoán sẵn.

Qua 3 vòng kiểm định và bước QC:
- Vòng 1 em đọc báo cáo của lo5: thấy Pedestrian bị gắn cả hai cờ L-Z (lệch ground +0.494m) và L-SIZE (chỉ 2/10 box lọt Bảng 4.3). Vì n=10 khá sát ngưỡng tối thiểu nên em bàn với P5 vòng 2 phải mở 3 mẫu Pedestrian soi camera xem có phải người thật không.
- Vòng 2 em phụ trách lo4: mở 3 Car khác frame là s04f07:p6, s05f09:p5 và s04f27:p7. Nhìn điểm LiDAR thấy rõ cụm điểm nóc xe và đầu xe bị tràn ra ngoài khung box ở cả 3 mẫu, trong khi toàn lô có 0/135 Car lọt Bảng 4.3. Em thử hệ số scale 1.16 cho cả 3 chiều (giữ nguyên tâm, không bật keep-base) trên 135 Car để xuất `lo4_fixed.json` rồi bàn giao cho P5 xác minh.
- Vòng 3 em rà lại lo3 (giữ nguyên file gốc do vòng 2 không đủ căn cứ xoay yaw).
- Chặng T6 QC: em chạy lệnh rút 60 box bằng seed `"11"`, chia đều cho 5 bạn chấm và trực tiếp chấm 20 box của lo2 (10 box) và lo3 (10 box). Ở lo2 dính 3 E6 + 2 E3 (trong đó có ca Bus s05f28:p9 dài 6.35m, lúc nhìn nhanh trên camera tưởng xe chở khách bình thường định bỏ qua nhưng soi lại Bảng 4.3 thì Bus phải 10-18.5m, nghi là minibus cần chốt lại quy ước). Ở lo3 dính 3 E6 + 2 E4 (s05f12:p21 và s05f24:p23 đều là xe hai bánh bị gán nhầm thành Car).

Một quyết định em đã đổi sau khi mở box: ban đầu em nghĩ lo2 và lo3 không dính lỗi hàng loạt như lo4, lo6 thì chắc sẽ Release được, cộng thêm lúc chạy `qc_sample.py summary` máy cũng gợi ý Release cho cả hai lô này vì mã E6 dừng đúng 3/10 (30%, chưa vượt quá 30%). Nhưng trực tiếp chấm hết 20 box thấy tổng lỗi chính của cả lo2 lẫn lo3 đều lên tới 5/10 (50%) lại thêm vụ taxonomy Bus và nhầm class E4, nên em chốt giữ Hold cho cả hai lô và ghi rõ lý do trong `decision.md`.

## Exit ticket

1. Lỗi cả lô và lỗi một box khác nhau ở tính hệ thống. Lỗi một box là sai sót rời rạc ở từng đối tượng cụ thể, ví dụ ở lo3 box s05f12:p21 gán nhầm xe hai bánh thành Car (E4) hay s05f12:p3 đặt vào dải cây phân cách (E6), không thể dùng một tham số chung để sửa. Còn lỗi cả lô thì xảy ra đồng loạt trên cả một class trong lô đó. Như lo4 dính lỗi L-SIZE trên cả 135 Car: trước khi sửa 0/135 xe nằm trọn Bảng 4.3 (trung vị dài 3.540m, rộng 1.486m, cao 1.274m) và 3 mẫu em mở ở vòng 2 đều bị co nhỏ tương tự nhau. Người khác có thể kiểm chứng lại ngay bằng `batch_report.json` và 3 box s04f07:p6, s05f09:p5, s04f27:p7.

2. Sau khi áp dụng phép sửa cho một lô, muốn giữ hay hoàn tác phải kiểm tra đủ hai điều kiện: chỉ số đo cả class sau sửa cải thiện rõ rệt, và phải mở xác minh trên ít nhất 2 box khác (độc lập với mấy mẫu vòng 2) xem thực tế có khớp hơn không. Với lo4, sau khi nhân 1.16 kích thước cho 135 Car thì tỷ lệ lọt Bảng 4.3 nhảy từ 0% lên 52.6% (trung vị thành 4.106 / 1.724 / 1.478m), đồng thời P5 mở hai box độc lập là s03f52:p31 và s04f27:p2 đều thấy khung ôm sát mái và đáy xe hơn nên nhóm mới giữ `lo4_fixed.json`. Nếu chỉ số tệ đi hoặc 2 box kiểm chéo bị phình/lệch nặng hơn thì bắt buộc hoàn tác.

3. Nếu sau khi sửa một lô chỉ còn 7 box đủ điều kiện QC thì nhóm kiểm đủ cả 7 box đó, chọn quyết định Hold và giữ nguyên Hold tới lúc nộp (không tự tạo thêm box giả). Phần giải thích số lượng thiếu ghi vào trường `qc_shortfall` trong `ket-qua/diagnosis.json`, và ghi rõ số mẫu thực tế cùng seed QC trong `ket-qua/decision.md`.
