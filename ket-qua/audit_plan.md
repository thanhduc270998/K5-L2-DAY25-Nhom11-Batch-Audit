# Kế hoạch kiểm định · Nhóm 11

## 1. Giả thuyết (mỗi giả thuyết có cách bác bỏ)

- H1 · `L-Z`: một class trong một lô bị lệch độ cao. Bác bỏ nếu với class có ít nhất 10 box, trung vị đáy box cách mốc VF không quá 0,25 m **và** trung vị `base − ground_z` không quá 0,30 m; khi kiểm bằng mắt, ít nhất 2/3 box nghi vấn không cho thấy cùng chiều lệch.
- H2 · `L-SIZE`: kích thước một class bị co giãn lặp lại. Bác bỏ nếu trung vị dài/rộng/cao đều nằm trong Bảng 4.3 và ít nhất 50% box của class nằm trọn trong bảng; chỉ áp dụng khi có ít nhất 10 box.
- H3 · `L-XY`: tâm box lệch khỏi tâm điểm LiDAR bên trong box theo cùng hướng. Bác bỏ nếu độ lớn vector của trung vị offset không quá 0,30 m hoặc dưới 50% box đủ điểm có offset lớn hơn 0,30 m; cần so với các lô khác và xem point-cloud/camera trước khi kết luận.
- H4 · `L-YAW`: Cyclist quay ngược so với Car gần nhất. Chỉ gắn cờ khi có ít nhất 5 Cyclist có Car trong 8 m và trên 30% có chênh yaw >135°; đây là tín hiệu, cần xác nhận trên ít nhất hai ảnh camera.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box và `base − ground_z` | Car, Truck, Bus, Cyclist, Pedestrian | Mốc đáy VF và mặt đất quanh box | n ≥ 10; >0,25 m so mốc hoặc >0,30 m so mặt đất |
| Trung vị dài/rộng/cao; tỷ lệ nằm trọn Bảng 4.3 | Từng class | Bảng 4.3 và cùng class ở 5 lô khác | n ≥ 10; trung vị ngoài bảng hoặc tỷ lệ trong bảng <50% |
| Vector tâm box đến tâm điểm bên trong box | Từng class | Các lô khác, point-cloud | n ≥ 10; median offset >0,30 m và ≥50% box có offset >0,30 m |
| Tỷ lệ Cyclist lệch yaw >135° với Car gần nhất ≤8 m | Cyclist | Các lô khác; kiểm ảnh camera | n ≥ 5; tỷ lệ >30%; chỉ là tín hiệu |
| Số và tỷ lệ cờ E1–E8 | Từng class | Các lô khác và từng box được xem | Báo cáo tỷ lệ; không tự kết luận lỗi cả lô |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách chọn: vòng 2 ưu tiên tối đa 3 box có tín hiệu cùng class, cùng kiểu lỗi; nếu không có cờ thì chọn mẫu ngẫu nhiên có ghi seed. Vòng 3 xem ít nhất 2 box khác các box dùng để chọn phép sửa. Chỉ dùng dự phòng khi bằng chứng mâu thuẫn hoặc thiếu; không vượt 40 lượt. T1 chưa mở box nào thuộc sáu lô Day 25.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo: xem tối đa 3 box có liên quan; chỉ coi là ứng viên lỗi cả lô khi ít nhất 2/3 box cho thấy cùng kiểu lệch, số đo vượt ngưỡng và lệch rõ so với các lô khác. Yaw cần kiểm camera ở ít nhất hai ảnh.
- Không có lỗi cả lô khi chỉ còn lỗi lẻ, chỉ số không lặp lại trên mẫu, hoặc tín hiệu nằm trong độ dao động giữa các lô; ghi lỗi lẻ vào ticket.
- Bằng chứng mâu thuẫn, mẫu quá ít hoặc không xem được camera/ground thì chọn Hold thay vì kết luận lỗi cả lô.
- Sau sửa, chạy lại cùng các chỉ số. Nếu chỉ số xấu hơn hoặc hai box xác minh không ủng hộ phép sửa, hoàn tác.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- Ghi chú thời điểm: bản kế hoạch này được lập sau khi đã xem báo cáo starter sơ bộ theo yêu cầu của nhóm. Vì vậy không thể coi đây là kế hoạch được khóa trước khi xem dữ liệu; không khai báo lùi giờ push. Chưa push kế hoạch lên GitHub.

## Cập nhật thực hiện · 11/12/2026 (ghi sau phân tích, không hồi tố)

- Người dùng giao AI thực hiện và cho phép xem ảnh; reviewer thực tế là AI, không giả lập P1–P5 luân phiên.
- E1/E4/E5/E7/E8 chưa có luật tự động; các trường này ghi null.
- 18 lượt chọn sửa + 4 lượt xác minh = 22/40; QC 60 box tách ngân sách.
- Chỉ sửa Car lo4/lo6; các class khác giữ nguyên khi bằng chứng chưa đủ. QC còn lỗi được đưa vào Rework/Hold.

### Bổ sung T1 · 11/12/2026

Sau khi người dùng xác nhận không có raw s03f25, tìm được s03f21 trong cả snapshot Day24 và raw lo1. Chạy detector Day14 lại và xem 10 box đầu pp_id 0–9, cộng 10 lượt cho lo1. Tổng T1+T4 = 32/40 (lo1=13, lo2=3, lo3=3, lo4=5, lo5=3, lo6=5), còn 8. Điều chuyển ngân sách chưa dùng giữa các lô; ghi thay đổi sau khi thực hiện, không sửa bảng kế hoạch gốc. T1 dùng file riêng, không thay đổi geometry các lô đã rút QC.
