# Ghi chú script · Nhóm 11

## 1. Quy tắc đo cả batch và ngưỡng sử dụng

Trong `src/batch_checks.py`, nhóm giữ 3 quy tắc cấp box từ Day 24 (`rule_base` cho E2 lệch > 0,3 m, `rule_size` cho E3 ngoài ±15% Bảng 4.3, `rule_points` cho E6 < 5 điểm) và viết thêm 4 quy tắc cấp lô kèm 1 quy tắc tổng hợp tỷ lệ cờ:

- `batch_rule_base` (`L-Z`): xét từng class có `n ≥ 10`. Gắn cờ nếu trung vị đáy box lệch mốc VF > 0,25 m **hoặc** trung vị `base − ground_z` lệch > 0,30 m.
- `batch_rule_size` (`L-SIZE`): xét từng class có `n ≥ 10`. Gắn cờ nếu trung vị `l/w/h` nằm ngoài Bảng 4.3 **hoặc** tỷ lệ box lọt trọn cả 3 chiều trong Bảng 4.3 dưới 50%.
- `batch_rule_xy` (`L-XY`): xét từng class có `n ≥ 10` box đạt ≥ 5 điểm. Tính độ lớn của vector trung vị `(median_dx, median_dy)` — ghi tách riêng `norm_median_points_vector_*` và `median_points_distance_*` để tránh nhầm giữa lệch cùng hướng với phân tán ngẫu nhiên. Gắn cờ khi norm vector > 0,30 m **và** ≥ 50% số box có khoảng cách tâm điểm > 0,30 m.
- `batch_rule_yaw` (`L-YAW`): xét khi có ≥ 5 `Cyclist` có `Car` gần nhất trong bán kính 8 m; gắn cờ tín hiệu nếu > 30% lệch yaw > 135°.
- `batch_rule_box_warning_rates`: tổng hợp tỷ lệ cờ E2, E3, E6 theo class; các mã chưa đo tự động (`E1`, `E4`, `E5`, `E7`, `E8`) ghi `null` cùng danh sách `unmeasured_codes`.

Để tránh một quy tắc che mất quy tắc khác (như `L-Z` đè `L-SIZE` ở `lo4`), script xuất một mục cho mỗi loại cờ xuất hiện trên cùng một lô và gắn `status: "screening_only"` để phân biệt bước sàng lọc với chẩn đoán cuối trong `diagnosis.json`.

Chạy toàn bộ pipeline cho ra **516 cờ box** trước sửa (`batch_report.json`, `flags.csv`) và giảm xuống còn **407 cờ box** sau sửa (`batch_report_sau_sua.json`) khi áp dụng scale `1,16` cho 135 `Car` ở `lo4` và `dz = -0,50 m` cho 128 `Car` ở `lo6`.

## 2. Cảnh báo nhầm nhóm đã gặp và nguyên nhân

- **`lo1` (`L-Z`, Cyclist) và `lo5` (`L-Z` + `L-SIZE`, Pedestrian):** Script báo lệch độ cao (`delta_ref_cyclist = +0,377 m` ở `lo1`, `median_base_minus_ground_pedestrian = +0,494 m` ở `lo5`) và lệch kích thước ở `lo5` (`inside_table_share = 20%`). Tuy nhiên khi mở 3 mẫu mỗi lô ở vòng 2, cả 3/3 mẫu `Cyclist` ở `lo1` và 3/3 mẫu `Pedestrian` ở `lo5` đều là box ma đặt lên thân/tán cây. Tán cây nằm cao hơn mặt đường làm kéo lệch trung vị độ cao chứ không phải lỗi dịch `z` hàng loạt của vật thật.
- **`lo2` (`L-XY`, Car):** Script báo `norm_median_points_vector_car = 0,465 m` với 100% box lệch > 0,30 m. Mở kiểm 3 mẫu (`s03f33:p4`, `s01f05:p14`, `s01f44:p20`) đều thấy xe thật và khung box đặt sát thân xe; nguyên nhân là tia LiDAR chỉ quét được mặt xe quay về phía cảm biến nên trọng tâm cụm điểm tự nhiên bị kéo lệch về phía đó.
- **`lo3` (`L-YAW`, Cyclist):** Có 41,2% `Cyclist` (7/17) lệch > 135° so với `Car` trong bán kính 8 m, nhưng khi soi 3 mẫu thì có box `s03f45:p3` là cây ven đường, còn hai mẫu xe hai bánh chưa đủ bằng chứng quay ngược đồng loạt.

## 3. Thứ script bỏ sót và cách nhóm bù bằng mở box

- **Box ma E6 mật độ điểm cao:** `rule_points` chỉ bắt box có `< 5` điểm, trong khi nhiều box ma đặt lên cây có vài trăm điểm (ví dụ `lo1` `s01f29:p37` có 434 điểm nhưng trên camera là bụi cây). Nhóm phát hiện lỗi này nhờ soi ảnh camera trong T4 và T6 QC.
- **Lỗi hướng (`E1`), nhầm class (`E4`), lệch tâm cục bộ (`E7`) và bỏ sót vật (`E5`):** Script không đo tự động được (ghi `null`). Nhóm bù bằng cách kiểm chéo camera/LiDAR ở 18 lượt vòng 2, 4 lượt xác minh độc lập vòng 3 và 60 box QC T6.
- **Sửa nhỏ công cụ kiểm hồ sơ:** Nhóm cập nhật regex MSSV trong `labkit/git_gate.py` để chấp nhận MSSV có chữ cái như `2A202603293` nhất quán giữa `TEAM.md` và `report/team/`, đồng thời pin `cvat-sdk` phiên bản `2.84.*` trong `requirements.txt` cho khớp máy chạy CVAT.
