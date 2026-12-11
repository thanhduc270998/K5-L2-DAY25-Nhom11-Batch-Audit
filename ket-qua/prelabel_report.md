# Pre-label có tiết kiệm công không · Nhóm 11

## Frame và nguồn dữ liệu

Chuyển từ s03f25 (người dùng không có raw) sang **s03f21**: frame này có trong snapshot Day24 nhóm, đồng thời ảnh/LiDAR có trong lo1 Day25. Dùng raw frame để chạy lại PointPillars Day14, không dùng prelabel Day25 làm kết quả detector. Cấu hình: `d14_2A202603293/best_config.json`; weights `third_party/PointPillars/pretrained/epoch_160.pth`; đầu ra 31 box.

Bản đối chiếu: 16 box s03f21 trích từ `Day24/ket-qua/snapshots/r2_L4_K2.csv`. Đây là bản có sẵn của nhóm, chưa có xác nhận riêng rằng Coach chọn đúng snapshot này làm v1.

**Đồng bộ hệ trục:** Day24 `ket-qua/guideline_v0.md` quy định +x trái, +y sau; Day25 LiDAR +x trước, +y trái. Tạo bản quy đổi riêng `local/day24_s03f21_v1_kitti.csv`: `x_new=-y_old; y_new=x_old; yaw_new=(yaw_old+π/2) mod 2π`. Giữ nguyên CSV trích gốc. Không đổi kích thước/z hoặc chỉnh v1 để khớp kết quả.

## Xử lý 10 box đầu theo pp_id

AI xem pp_id 0–9 bằng camera/LiDAR dựng cục bộ, không phải thao tác UI CVAT. Giữ 9; sửa pp_id=1 (Car) yaw +π vì camera03/01 cho thấy đuôi xe nhưng mũi tên ban đầu hướng về cảm biến. pp_id=9 bị SUV che một phần, giữ tạm và ghi chưa chắc chắn. 21 box còn lại giữ nguyên **chưa được rà**. Người đi bộ kéo vali xuất hiện gần xe trắng pp_id=8 là ứng viên vật bị bỏ sót; chưa định vị 3D đủ tin cậy nên chưa thêm box và chưa khẳng định hoàn tất kiểm thiếu vật.

Đã tính 10 lượt này vào audit_log.csv của lo1, tổng ngân sách T1+T4 là 32/40. `pN` trên các dòng T1 là vị trí trong file T1, không phải vị trí box của prelabel lo1.

## Ba phép so sánh (cùng hệ trục)

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa |
|---|---:|---:|---:|---:|---:|
| prelabel → bản tham chiếu T1 AI | 30 | 1 | 0 | 0 | 0,5 |
| prelabel → Day24 v1 quy đổi | 13 | 2 | 16 | 1 | 6,8 |
| bản tham chiếu T1 AI → Day24 v1 quy đổi | 12 | 3 | 16 | 1 | 7,3 |

“Giữ 30” là kết quả so file, không phải đã kiểm 30 box. Công 0,5 không đại diện công sửa sạch toàn frame. Vẽ 16 box đối chiếu từ đầu có công 16; prelabel → v1 tiết kiệm theo công thức 57,5%. Sau sửa yaw, sai khác với v1 tăng 0,5: bản v1 vẫn có hướng cũ. Cần phân xử độc lập, không dùng chính bản v1 chưa kiểm để phủ nhận bằng chứng camera hoặc khẳng định nhãn AI là chuẩn.

Nếu không quy đổi trục, hai phép so với v1 đều ra xóa 31/thêm 16, công 25,3. Đây là so sai hệ trục, được lưu riêng để truy vết và không dùng kết luận model.

## Ba ví dụ tin / không tin

1. pp_id=0, Car: 693 điểm và hai camera01/06 xác nhận xe thật, box bám thân xe; giữ.
2. pp_id=1, Car: vật có thật nhưng hướng mũi tên ngược đầu xe trên camera03/01; sửa yaw +π, chờ xác nhận độc lập do bất đồng với v1.
3. pp_id=9, Cyclist: 94 điểm nhưng camera06 bị SUV che; số điểm không chứng minh đúng class, giữ tạm với bất định.

## Day24 checks và tái lập

Chạy 9 quy tắc nguyên bản trong Day24 `ket-qua/checks.py` trên 31 prelabel: **34 cờ**. Adapter dùng lookup rõ ràng `s03f21 → data/lo1/lidar/s03f21.bin`, vì gói lô chỉ có vài frame nên không thể dùng thứ tự glob của nguyên sequence. Không giả lập các frame còn thiếu. Nguồn loader được ghi trong `local/t1_s03f21_costs.json`.

```sh
python local/run_t1_available.py
python scripts/prelabel.py to-csv local/t1_s03f21_pre.json --out local/t1_s03f21_pre.csv
python scripts/prelabel.py cost local/t1_s03f21_pre.csv local/t1_s03f21_final.csv --frame s03f21
python scripts/prelabel.py cost local/t1_s03f21_pre.csv local/day24_s03f21_v1_kitti.csv --frame s03f21
python scripts/prelabel.py cost local/t1_s03f21_final.csv local/day24_s03f21_v1_kitti.csv --frame s03f21
```

## Giới hạn còn lại

Đã có JSON/CSV trước-sau, ba phép cost, ảnh kiểm 10 box và cờ Day24 tại local/. ZIP một frame sẵn ở `local/t1_s03f21_cvat.zip`. Chưa import/xuất job CVAT do hệ thống xét duyệt hành động CVAT hết hạn mức; chưa thực hiện sửa tay trong UI. Chưa được Coach xác nhận frame/v1 thay thế; chưa hoàn tất vật bị bỏ sót. Đây là phần T1 tham chiếu offline có bằng chứng, chưa tuyên bố đạt toàn bộ yêu cầu thực hành CVAT.
