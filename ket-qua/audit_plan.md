# Kế hoạch kiểm định · Nhóm 11

## 1. Giả thuyết (mỗi giả thuyết có cách bác bỏ)

- **H1 · `L-Z`:** Một class trong một lô bị lệch độ cao đồng loạt. Bác bỏ nếu class có `n ≥ 10` có trung vị đáy box cách mốc VF ≤ 0,25 m **và** trung vị `base − ground_z` ≤ 0,30 m; hoặc khi soi trực tiếp ít nhất 2/3 box nghi vấn không bị lệch cùng chiều.
- **H2 · `L-SIZE`:** Kích thước một class bị co hoặc giãn lặp lại. Bác bỏ nếu trung vị dài/rộng/cao đều nằm trong Bảng 4.3 và ít nhất 50% số box của class lọt trọn bảng (áp dụng khi `n ≥ 10`).
- **H3 · `L-XY`:** Tâm box bị dịch khỏi tâm cụm điểm LiDAR bên trong box theo cùng hướng. Bác bỏ nếu độ lớn vector của trung vị `(dx, dy)` ≤ 0,30 m hoặc dưới 50% số box đủ điểm có độ lệch > 0,30 m; bắt buộc đối chiếu mặt quét LiDAR và camera trước khi chốt.
- **H4 · `L-YAW`:** Cyclist quay ngược so với Car gần nhất. Chỉ gắn cờ khi có ít nhất 5 Cyclist có Car trong bán kính 8 m và trên 30% lệch yaw > 135°; xem như tín hiệu sàng lọc, cần xác nhận hướng vật thật trên ít nhất hai góc camera.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy box và `base − ground_z` | Car, Truck, Bus, Cyclist, Pedestrian | Mốc đáy VF và mặt đất quanh box | `n ≥ 10`; lệch mốc > 0,25 m hoặc lệch ground > 0,30 m |
| Trung vị dài/rộng/cao; tỷ lệ lọt trọn Bảng 4.3 | Từng class | Bảng 4.3 và 5 lô còn lại | `n ≥ 10`; trung vị ngoài bảng hoặc tỷ lệ trong bảng < 50% |
| Vector từ tâm box tới tâm điểm bên trong box | Từng class | Các lô còn lại và point cloud | `n ≥ 10`; norm vector trung vị > 0,30 m và ≥ 50% box lệch > 0,30 m |
| Tỷ lệ Cyclist lệch yaw > 135° với Car gần nhất ≤ 8 m | Cyclist | Các lô khác và ảnh camera | `n ≥ 5`; tỷ lệ > 30% (chỉ là tín hiệu) |
| Số và tỷ lệ cờ E1–E8 | Từng class | Các lô khác và mẫu đã soi | Ghi tỷ lệ theo class, không tự kết luận lỗi cả lô |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách chọn mẫu: vòng 2 ưu tiên tối đa 3 box có cờ cùng class, cùng kiểu lỗi (chọn khác frame để tránh trùng bối cảnh); lô không có cờ thì rút mẫu ngẫu nhiên có ghi seed. Vòng 3 mở ít nhất 2 box độc lập (khác các box vòng 2) để kiểm chéo phép sửa. Chỉ dùng dự phòng khi bằng chứng mâu thuẫn; tổng lượt `opened=Y` không vượt 40.

## 4. Khi nào dừng, khi nào kết luận

- Có cảnh báo từ script: mở tối đa 3 box liên quan. Chỉ chốt ứng viên lỗi cả lô khi ít nhất 2/3 box lệch cùng chiều, số đo vượt ngưỡng và tách rõ khỏi mặt bằng các lô còn lại. Với yaw, phải xác nhận hướng vật thật trên ít nhất hai ảnh camera.
- Chốt không có lỗi cả lô (`L-NONE`) khi mẫu kiểm chỉ gặp lỗi lẻ, box ma trên cây hoặc tín hiệu nằm trong dao động bình thường của LiDAR; ghi các lỗi lẻ nổi bật vào phiếu lỗi.
- Nếu bằng chứng mâu thuẫn, mẫu quá ít hoặc góc camera bị che không xác nhận được thì chọn `Hold` thay vì sửa liều cả lô.
- Sau khi sửa bằng `fix_lot.py`, chạy lại đúng bộ chỉ số. Nếu chỉ số xấu hơn hoặc 2 box xác minh độc lập không ủng hộ phép sửa thì hoàn tác ngay.

## 5. Thay đổi sau khóa

- **Thay đổi 15:15:** Điều chỉnh quy tắc đếm cờ trong `batch_checks.py` chỉ tính tự động 3 mã `E2`, `E3`, `E6`; các mã `E1`, `E4`, `E5`, `E7`, `E8` để `null` do không đủ tin cậy nếu đo thuần bằng hình học, nhóm bù bằng lượt soi camera ở T4 và T6.
- **Thay đổi 15:40:** Ở chặng T1, nhóm chuyển sang frame `s03f21` (thuộc `lo1`, có sẵn bản đối chiếu Day 24 của nhóm) và mở 10 box đầu theo `pp_id`, nên cộng 10 lượt vào `lo1` trong `audit_log.csv`. Nhóm điều chuyển phần dự phòng chưa dùng của các lô không sửa (`lo2`, `lo3`, `lo5`) để giữ tổng ngân sách ở mức **32/40 lượt** (`lo1=13`, `lo2=3`, `lo3=3`, `lo4=5`, `lo5=3`, `lo6=5`), vẫn còn dư 8 lượt.
- **Thay đổi 16:35:** Ở `lo6`, vòng 2 chỉ kiểm chứng 3 mẫu `Car` trước khi sửa nên nhóm giới hạn phép hạ `dz = -0,50 m` cho riêng class `Car` (128 box), không tự mở rộng sang `Cyclist`/`Pedestrian` khi chưa kiểm mẫu trước sửa; phần `Cyclist` còn lệch độ cao phát hiện ở QC được chuyển sang `Rework`.
