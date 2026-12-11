# Báo cáo lỗi model · Nhóm 11

## 1. Tóm tắt

Qua sàng lọc bằng `src/batch_checks.py` và mở kiểm 32 lượt (10 lượt T1, 18 lượt vòng 2, 4 lượt vòng 3), nhóm xác nhận hai lỗi hàng loạt trên class `Car`: **lo4** bị co kích thước (`L-SIZE`, 0/135 box lọt trọn Bảng 4.3) và **lo6** bị nâng độ cao (`L-Z`, trung vị đáy cao hơn mặt đất `0,518 m`). Nhóm đã sửa riêng `Car` ở `lo4` (scale `1,16` giữ tâm, tỷ lệ trong bảng tăng lên `52,6%`) và `lo6` (`dz = -0,50 m`, trung vị `base − ground` còn `0,018 m`), giảm tổng số cờ tự động từ 516 xuống 407. Tuy nhiên, lượt QC 60 box sau sửa cho thấy lỗi box ma trên cây/bụi cây (`E6`) lặp lại ở cả 6 lô (30%–44% mẫu mỗi lô) và `lo6` vẫn còn `E2` ở `Cyclist` (3/9 mẫu), nên không lô nào đủ sạch để `Release`.

## 2. Lỗi theo class × khoảng cách × batch

Mỗi ô là **số cờ box / số box** trong khoảng cách tương ứng, tính từ `ket-qua/flags.csv` ghép với `data/lo*/prelabel.json` (một box có thể dính nhiều hơn một mã cờ nên tử số có thể lớn hơn mẫu số; ô không có box ghi `0/0`).

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
| --- | --- | ---: | ---: | ---: | --- |
| lo1 | Car | 11/29 | 25/55 | 27/57 | `flags.csv` + `lo1/prelabel.json` |
| lo1 | Cyclist | 7/9 | 23/35 | 9/25 | `flags.csv` + `lo1/prelabel.json` |
| lo1 | Pedestrian | 0/1 | 4/3 | 4/5 | `flags.csv` + `lo1/prelabel.json` |
| lo2 | Car | 1/17 | 3/17 | 4/27 | `flags.csv` + `lo2/prelabel.json` |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | `flags.csv` + `lo2/prelabel.json` |
| lo2 | Bus | 0/0 | 0/0 | 1/2 | `flags.csv` + `lo2/prelabel.json` |
| lo2 | Cyclist | 0/3 | 8/16 | 5/11 | `flags.csv` + `lo2/prelabel.json` |
| lo2 | Pedestrian | 1/3 | 0/5 | 2/5 | `flags.csv` + `lo2/prelabel.json` |
| lo3 | Car | 4/31 | 7/43 | 24/64 | `flags.csv` + `lo3/prelabel.json` |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | `flags.csv` + `lo3/prelabel.json` |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 | `flags.csv` + `lo3/prelabel.json` |
| lo4 | Car | 25/28 | 36/51 | 32/56 | `flags.csv` + `lo4/prelabel.json` |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | `flags.csv` + `lo4/prelabel.json` |
| lo4 | Pedestrian | 0/0 | 0/2 | 3/3 | `flags.csv` + `lo4/prelabel.json` |
| lo5 | Car | 8/29 | 21/36 | 17/58 | `flags.csv` + `lo5/prelabel.json` |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | `flags.csv` + `lo5/prelabel.json` |
| lo5 | Pedestrian | 3/2 | 4/6 | 3/2 | `flags.csv` + `lo5/prelabel.json` |
| lo6 | Car | 30/32 | 35/51 | 34/45 | `flags.csv` + `lo6/prelabel.json` |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | `flags.csv` + `lo6/prelabel.json` |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 | `flags.csv` + `lo6/prelabel.json` |

Ở các lô không bị lỗi kích thước hay độ cao trên `Car` (`lo1`, `lo2`, `lo3`, `lo5`), mật độ cờ của `Car` tăng dần theo khoảng cách (30–50 m cao hơn hẳn < 15 m do điểm LiDAR thưa dần). Riêng `lo4` và `lo6` có tỷ lệ cờ `Car` vọt cao ngay từ vùng gần `< 15 m` (25/28 ở `lo4`, 30/32 ở `lo6`), đúng dấu hiệu lỗi đồng loạt trên cả class chứ không phải do khoảng cách xa.

## 3. Nguyên nhân gốc và kết quả QC sau sửa

| Batch | QC (`n`) | Lỗi chính | E6 chính | Quyết định | Nguyên nhân gốc | Bằng chứng |
| --- | ---: | ---: | ---: | --- | --- | --- |
| lo1 | 10 | 4 | 4 | Rework | `model` | 3/3 mẫu `Cyclist` vòng 2 và 4/10 mẫu QC là box ma đặt lên cây/bụi cây; không phải lỗi dịch `z` cả lô. |
| lo2 | 10 | 5 | 3 | Hold | `quy trình` | 3/3 mẫu `Car` vòng 2 bác bỏ `L-XY`; QC có 3/10 E6, 2/10 E3 (gồm `Bus` `s05f28:p9` dài 6,35 m nghi minibus cần chốt taxonomy) và nhiều góc che khuất. |
| lo3 | 10 | 5 | 3 | Hold | `quy trình` | Chưa đủ căn cứ xoay `L-YAW` vì mẫu có box cây (`s03f45:p3`); QC có 3/10 E6 và 2/10 E4 (gán nhầm xe hai bánh thành `Car`), cần rà lại quy tắc phân loại. |
| lo4 | 9 | 6 | 4 | Rework | `model` | Đã sửa xong `L-SIZE` cho 135 `Car` (scale `1,16`), nhưng QC vẫn dính 4/9 E6 trên cây/vỉa hè, 1 E2 và 1 E7 (`s04f27:p1`). |
| lo5 | 12 | 6 | 4 | Rework | `model` | 3/3 mẫu `Pedestrian` vòng 2 đều là thân cây; QC lặp lại 4/12 E6 cùng 1 E7 và 1 E2. |
| lo6 | 9 | 7 | 4 | Rework | `model` | Đã hạ `dz = -0,50 m` cho 128 `Car` (2/2 box kiểm chéo tốt), nhưng QC phát hiện 3/9 là `Cyclist` thật vẫn lơ lửng 0,333–0,549 m kèm 4/9 E6. |

## 4. So với Day 24

- **Cờ tự động không thể dùng thay cho việc mở soi:** Ở Day 24, bộ 9 quy tắc của nhóm đạt recall `112/152 = 73,7%` nhưng precision chỉ `112/319 = 35,1%` (riêng `R_OCCLUDED_RAY` là `16/80 = 20,0%`, `R_CENTER_OVERFLOW` `1/10 = 10,0%`, `R_VAN_HEIGHT` `5/37 = 13,5%`). Sang Day 25, hiện tượng cảnh báo nhầm lặp lại đúng bản chất: `batch_rule_base` ở `lo1`/`lo5` và `batch_rule_xy` ở `lo2` đều nổ cờ vì tán cây hoặc LiDAR quét một phía.
- **Lỗi đồng thuận từ pre-label:** Ở Day 24, nhóm từng ghi nhận `187/345` box bị giữ nguyên từ `r0` qua các vòng chỉnh vì nhiều người cùng tin khung dựng sẵn. Sang Day 25, model sinh ra lượng lớn box ma E6 đặt trên cây có mật độ điểm rất cao (như `s01f29:p37` 434 điểm); nếu chỉ nhìn BEV hoặc lọc theo số điểm mà không mở camera, người rà rất dễ giữ nhầm box ma hoặc đi hạ `z` cả class theo số thống kê sai.
- **Khác biệt chính:** Lỗi ở Day 24 chủ yếu là lỗi cục bộ từng box do thao tác người gán (lệch nhẹ biên, sót xe xa, khác ngưỡng taxonomy), còn Day 25 xuất hiện thêm lỗi biến đổi đồng loạt theo cả class (`Car` co 1/1,16 ở `lo4`, `Car` và `Cyclist` nâng ~0,5 m ở `lo6`) xen lẫn lỗi nền `E6` dày đặc của detector.

## 5. Phần chưa xem và giới hạn

- **Lỗi bỏ sót vật thể (`E5`) và `E8`:** Mẫu QC 60 box được rút từ danh sách box có sẵn nên chỉ kiểm được sai số trên box đã dự đoán, chưa đo được tỷ lệ vật thể bị model bỏ sót trên toàn bộ 36 frame.
- **Ngoài bán kính 50 m:** Các box xa hơn 50 m nằm ngoài phạm vi đánh giá theo quy định của bài.
- **Phạm vi chưa sửa ở `lo6`:** Do vòng 2 chỉ kiểm 3 mẫu `Car`, nhóm chưa sửa `Cyclist` và `Pedestrian` ở `lo6`; khi chuyển `Rework`, cần đo riêng độ lệch `z` của `Cyclist` rồi rút lại mẫu QC mới.
- **Mẫu che khuất nặng:** Box `lo6` `s01f43:p4` bị xe xanh che trên cam05/06 nên nhận định E6 còn độ bất định, cần kiểm kỹ thêm khi rework (kể cả bỏ mẫu này, `lo6` vẫn còn 3/8 E6 và 3/8 E2 vượt ngưỡng 30%).
