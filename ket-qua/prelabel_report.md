# Pre-label có tiết kiệm công không · Nhóm 11

Frame Day 24 đã đo: **s03f21** · bản CSV sau khi sửa: `local/t1_s03f21_final.csv` · bản đối chiếu Day 24 v1 quy đổi: `local/day24_s03f21_v1_kitti.csv`

## Nguồn dữ liệu và đồng bộ hệ trục

Nhóm chọn frame `s03f21` vì có cả snapshot Day 24 của nhóm (`r2_L4_K2.csv`, 16 box) lẫn dữ liệu LiDAR/camera raw trong `data/lo1/`. Nhóm chạy lại PointPillars Day 14 với cấu hình `d14_2A202603293/best_config.json` và weights `epoch_160.pth` để sinh 31 box pre-label gốc (không lấy trực tiếp `prelabel.json` của Day 25).

Do guideline Day 24 quy định trục `+x` sang trái, `+y` về sau còn Day 25 dùng hệ KITTI (`+x` ra trước, `+y` sang trái), nhóm quy đổi riêng bản Day 24 v1 sang `local/day24_s03f21_v1_kitti.csv` theo phép xoay `x_new = -y_old`, `y_new = x_old`, `yaw_new = (yaw_old + π/2) mod 2π`, giữ nguyên kích thước, `z` và file CSV gốc. Nếu so mà quên đổi trục thì hai phép so với v1 đều báo xóa 31 / thêm 16 (công 25,3) — kết quả sai hệ trục này bị loại khỏi phần đánh giá.

## Kết quả đo công sửa

P1 rà 10 box đầu theo `pp_id` (0–9): giữ 9 box và sửa 1 box (`pp_id=1`, xoay `yaw +π` vì cam03/01 thấy rõ đuôi xe nhưng mũi tên ban đầu lại hướng về xe cảm biến). Box `pp_id=9` (Cyclist) bị SUV che một phần nên tạm giữ nguyên. Ngoài ra, gần xe trắng `pp_id=8` có người đi bộ kéo vali bị model bỏ sót, nhưng góc nhìn không đủ rõ để dựng khung 3D chính xác nên nhóm ghi chú riêng. 21 box còn lại giữ nguyên (chưa đụng tới trong 10 box đầu). Cả 10 lượt soi này được ghi vào `ket-qua/audit_log.csv` (pass `T1`), tính chung vào ngân sách 32/40 của nhóm.

Lệnh chạy:

```sh
python scripts/prelabel.py to-csv local/t1_s03f21_pre.json --out local/t1_s03f21_pre.csv
python scripts/prelabel.py cost local/t1_s03f21_pre.csv local/t1_s03f21_final.csv --frame s03f21
python scripts/prelabel.py cost local/t1_s03f21_pre.csv local/day24_s03f21_v1_kitti.csv --frame s03f21
python scripts/prelabel.py cost local/t1_s03f21_final.csv local/day24_s03f21_v1_kitti.csv --frame s03f21
```

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (`0,3·xóa + 1·thêm + 0,5·sửa`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| pre-label → bản nhóm sửa (10 box đầu) | 30 | 1 | 0 | 0 | 0,5 |
| pre-label → Day 24 v1 (đã quy đổi trục) | 13 | 2 | 16 | 1 | 6,8 |
| bản nhóm sửa → Day 24 v1 (đã quy đổi trục) | 12 | 3 | 16 | 1 | 7,3 |

Vẽ mới hoàn toàn 16 box theo bản đối chiếu v1 tốn `16 × 1 = 16,0` công. Khi sửa từ pre-label về v1 tốn `6,8` công, tức tiết kiệm được **(16,0 − 6,8) / 16,0 = 57,5%** công so với vẽ tay từ đầu. Lưu ý con số `0,5` công ở dòng đầu chỉ phản ánh phần chỉnh trong 10 box đầu tiên, chưa phải công làm sạch cả 31 box của frame; ngoài ra sau khi xoay `pp_id=1`, độ lệch với bản v1 tăng thêm `0,5` vì chính bản v1 Day 24 vẫn đang giữ hướng cũ chưa rà lại.

Chạy lại bộ 9 quy tắc `checks.py` của Day 24 trên 31 box pre-label sinh ra **34 cờ**:
- **Một lỗi `checks.py` bắt được:** các box kích thước/độ cao lệch mốc và box ít điểm ở xa.
- **Một lỗi `checks.py` bỏ sót:** lỗi xoay ngược đầu–đuôi `180°` của `Car` `pp_id=1` và người đi bộ kéo vali gần `pp_id=8` (không có box nên luật trên box không thể thấy).

## 3 ví dụ tin / không tin từ 10 box đầu

| Frame | box_id (file T1) | Class | Quan sát | Tin hay không |
| --- | --- | --- | --- | --- |
| s03f21 | p1 (`pp_id=0`) | Car | 693 điểm LiDAR, cam01 và cam06 thấy rõ xe, khung bao sát thân xe | **Tin** — giữ nguyên |
| s03f21 | p2 (`pp_id=1`) | Car | Xe thật nhưng mũi tên hướng ngược hẳn so với đuôi xe trên cam03/01 | **Không tin** — phải xoay `yaw +π` |
| s03f21 | p10 (`pp_id=9`) | Cyclist | Có 94 điểm trong box nhưng cam06 bị SUV che khuất phần lớn | **Không tin hoàn toàn** — số điểm không đủ khẳng định class, tạm giữ và đánh dấu cần xem kỹ |

Nhóm tin pre-label của model ở nhóm `Car` khoảng cách gần (< 20 m), ít bị che khuất và mật độ điểm cao (như `pp_id=0`, `pp_id=2`–`8`), vì tâm và kích thước đã bám khá sát thân xe; ngược lại không tin hướng `yaw` của xe đậu xa/ngược chiều và các đối tượng nhỏ (`Cyclist`, `Pedestrian`) bị che khuất hoặc đứng gần hàng cây.
