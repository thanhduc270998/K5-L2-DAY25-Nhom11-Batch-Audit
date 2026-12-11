# Quyết định cho 6 batch · Nhóm 11

Seed QC: `random.seed("11")` · lệnh rút mẫu và tổng hợp (chạy sau khi giữ hai tệp sửa `lo4_fixed.json` và `lo6_fixed.json`):

```sh
python scripts/qc_sample.py draw data --group 11 --fixed ket-qua --out ket-qua/qc.csv
python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua
```

Tổng số box QC đã kiểm: **60 box** (`lo1=10`, `lo2=10`, `lo3=10`, `lo4=9`, `lo5=12`, `lo6=9`), chia theo các thành viên P1–P5 trong `ket-qua/qc.csv`. Mọi dòng giữ nguyên mã băm `lot_sha256` của tệp nhãn cuối và nhóm không thay đổi geometry sau khi rút mẫu.

| Batch | Quyết định | Lỗi hàng loạt (trước sửa) | QC `n` | Số lỗi `chinh` | Số lỗi `nang` | Nguyên nhân gốc | Số liệu & giải thích |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| lo1 | Rework | `L-NONE` | 10 | 4 | 0 | `model` | E6 lặp `4/10` (40% > 30%), chủ yếu box ma bao cây; cờ `L-Z` Cyclist do cây gây nhiễu nên không dịch `z`. |
| lo2 | Hold | `L-NONE` | 10 | 5 | 0 | `quy trình` | E6 `3/10` (30%), E3 `2/10`; script gợi ý `Release` nhưng tổng lỗi chính `5/10` (50%) kèm nghi vấn taxonomy `Bus` dài 6,35 m (`s05f28:p9`) và nhiều góc bị che nên giữ `Hold`. |
| lo3 | Hold | `L-NONE` | 10 | 5 | 0 | `quy trình` | E6 `3/10` (30%), E4 `2/10` (xe hai bánh bị gán `Car`); script gợi ý `Release` nhưng tổng lỗi chính `5/10` (50%) và tín hiệu `L-YAW` chưa khép lại được nên giữ `Hold`. |
| lo4 | Rework | `L-SIZE` (Car) | 9 | 6 | 0 | `model` | Đã sửa `Car` (scale `1,16`, tỷ lệ lọt Bảng 4.3 tăng `0% → 52,6%`), nhưng QC vẫn dính E6 `4/9` (44,4%), 1 E2 và 1 E7 nên chưa thể `Release`. |
| lo5 | Rework | `L-NONE` | 12 | 6 | 0 | `model` | E6 lặp `4/12` (33,3% > 30%), kèm 1 E2 và 1 E7; 3/3 mẫu `Pedestrian` vòng 2 là cây nên không áp dụng sửa hàng loạt. |
| lo6 | Rework | `L-Z` (Car) | 9 | 7 | 0 | `model` | Đã hạ `dz = -0,50 m` cho 128 `Car` (`base − ground` từ `0,518 → 0,018 m`), nhưng QC vẫn còn E2 trên `Cyclist` `3/9` (33,3%) và E6 `4/9` (44,4%; bỏ mẫu `s01f43:p4` bị che vẫn còn `3/8 = 37,5%`). |

## Luật quyết định nhóm dùng

Nhóm giữ khung ngưỡng gợi ý trong `README.md`: một mã lỗi mức `chinh`/`nang` lặp trên **30%** mẫu QC thì chọn `Rework`; lô thiếu mẫu hoặc còn bằng chứng chưa ngã ngũ thì chọn `Hold`. Nhóm chỉ siết chặt hơn ở `lo2` và `lo3`: dù không có đơn lẻ một mã vượt quá 30% (`E6` đều đúng mốc `3/10 = 30%`, nên `qc_sample.py summary` gợi ý `Release`), tổng tỷ lệ lỗi chính ở cả hai lô đều chạm **50%** (`5/10`), cộng thêm tranh cãi taxonomy `Bus`/minibus ở `lo2` và nhầm class `E4` ở `lo3`. Thay vì đẩy `Release` mạo hiểm, nhóm chốt `Hold` để rà lại quy tắc và kiểm bổ sung.

Lưu ý tách bạch hai cột trong `diagnosis.json`: `flag`/`type` phản ánh lỗi hàng loạt được xác nhận trước khi sửa (nên `lo4` ghi `L-SIZE`, `lo6` ghi `L-Z`), còn `verdict` đánh giá chất lượng tệp cuối sau khi QC. Với `lo6`, vì QC phát hiện `Cyclist` vẫn lơ lửng `0,333–0,549 m`, nhóm để `Rework` để xử lý riêng `Cyclist` rồi rút QC lại thay vì tự sửa thêm ngoài phạm vi đã kiểm chéo ở vòng 2–3.
