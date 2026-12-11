# Báo cáo lỗi model · Nhóm 11 · BẢN ĐANG XÁC MINH

## 1. Tóm tắt

Starter report gắn tín hiệu độ cao ở lo1, lo4, lo5, lo6; tín hiệu tâm điểm LiDAR ở lo2 và lo6; tín hiệu yaw Cyclist ở lo3 và lo6. Tín hiệu kích thước đáng chú ý là Car lo4 (0/135 box nằm trọn Bảng 4.3) và Pedestrian lo5 (2/10). Đây mới là cảnh báo đo tự động từ pre-label/LiDAR, chưa có xác nhận trên CVAT, nên chưa đủ căn cứ kết luận lô hỏng hoặc gán nguyên nhân gốc.

## 2. Cờ theo class × khoảng cách × batch

Mỗi ô là **số cờ E / số box** trong khoảng cách đó, tính từ `flags.csv` và `prelabel.json`. Cờ có thể gồm nhiều mã trên một box; đây không phải số lỗi đã xác minh.

| Batch | Class | <15 m | 15–30 m | 30–50 m |
|---|---|---:|---:|---:|
| lo1 | Car | 11/29 | 25/55 | 27/57 |
| lo1 | Cyclist | 7/9 | 23/35 | 9/25 |
| lo1 | Pedestrian | 0/1 | 4/3 | 4/5 |
| lo2 | Car | 1/17 | 3/17 | 4/27 |
| lo2 | Truck | 0/3 | 1/3 | 0/2 |
| lo2 | Bus | 0/0 | 0/0 | 1/2 |
| lo2 | Cyclist | 0/3 | 8/16 | 5/11 |
| lo2 | Pedestrian | 1/3 | 0/5 | 2/5 |
| lo3 | Car | 4/31 | 7/43 | 24/64 |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 |
| lo4 | Car | 25/28 | 36/51 | 32/56 |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 |
| lo4 | Pedestrian | 0/0 | 0/2 | 3/3 |
| lo5 | Car | 8/29 | 21/36 | 17/58 |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 |
| lo5 | Pedestrian | 3/2 | 4/6 | 3/2 |
| lo6 | Car | 30/32 | 35/51 | 34/45 |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 |

Nguồn: `ket-qua/flags.csv`, ghép theo frame và vị trí box trong `prelabel.json`. Các lớp/khoảng cách không có box được ghi `0/0`.

## 3. Xác minh ảnh và QC sau sửa

AI xem 18 box lựa chọn và 4 box độc lập xác minh. Lo4 có 3/3 Car nhỏ so vật thật; lo6 có 3/3 Car nâng cao. Đã sửa 135 Car lo4 và 128 Car lo6. 60 box QC được rút sau sửa, seed 11.

| Lô | n QC | Lỗi chính | E6 chính | Quyết định |
|---|---:|---:|---:|---|
| lo1 | 10 | 4 | 4 | Rework |
| lo2 | 10 | 5 | 3 | Hold |
| lo3 | 10 | 5 | 3 | Hold |
| lo4 | 9 | 6 | 4 | Rework |
| lo5 | 12 | 6 | 4 | Rework |
| lo6 | 9 | 7 | 4 | Rework |

E6 xuất hiện ở nhiều lô, thường trên cây/bụi cây. Đây là điểm yếu model dùng chung, không tự chứng minh một phép biến đổi hình học làm hỏng cả lô. Các giả thuyết L-Z lo1/lo5 và L-XY lo2 chưa được mẫu ảnh ủng hộ; L-YAW lo3 chưa đủ kết luận. Lo4 đã giảm lỗi kích thước nhưng chưa hết lỗi box; lo6 còn E2 Cyclist vì chỉ sửa Car.

Nguyên nhân gốc của lỗi kích thước/độ cao vẫn là giả thuyết nhãn/model; chưa có provenance hoặc đáp án Coach để khẳng định nguồn can thiệp. `diagnosis.json` ghi lựa chọn làm việc tạm thời và trạng thái AI.

## 4. So với Day 24

Trong báo cáo Day 24 của nhóm, script 9 luật có recall 112/152 = 73,7% nhưng precision tối thiểu 112/319 = 35,1%; `R_OCCLUDED_RAY` có 16/80 = 20,0% precision, `R_CENTER_OVERFLOW` 1/10 = 10,0%, và `R_VAN_HEIGHT` 5/37 = 13,5%. Điều này nhắc nhóm không được xem cờ tự động là nhãn lỗi. Day 24 cũng ghi nhận 187/345 box được giữ nguyên từ r0 qua các lượt; đồng thuận không loại trừ lỗi chung từ pre-label. Day 25 vì vậy cần xác minh độc lập trên camera/box khác trước khi sửa cả lô.

## 5. Giới hạn

60 đánh giá là nhãn tham chiếu AI, không phải QC độc lập của con người. Một số camera bị che, một mẫu E6 lo6 có độ tin cậy thấp; ghi rõ tại qc.csv. E5 cần kiểm toàn frame để tìm vật bị bỏ sót; E8 chưa đánh giá đầy đủ. Không tuyên bố recall hoặc độ chính xác tuyệt đối từ các cờ này.
