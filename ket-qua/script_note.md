# Ghi chú script · Nhóm 11

## Quy tắc và ngưỡng

- `batch_rule_base`: từng class n≥10; trung vị đáy so VF lệch >0,25 m hoặc trung vị `base − ground_z` lệch >0,30 m.
- `batch_rule_size`: từng class n≥10; median l/w/h ngoài Bảng 4.3 hoặc tỷ lệ cùng thỏa cả ba khoảng <50%.
- `batch_rule_xy`: n≥10 box có ≥5 điểm. Đo **norm của vector (median dx, median dy)**, không phải median khoảng cách. Cảnh báo nếu norm >0,30 m và ≥50% box có norm riêng >0,30 m. Đầu ra ghi riêng `norm_median_points_vector_*` và `median_points_distance_*`.
- `batch_rule_yaw`: ≥5 Cyclist có Car gần nhất ≤8 m; tỷ lệ lệch >135° vượt 30%. Chỉ là giả thuyết cần đối chiếu hướng vật thật ở hai ảnh.
- Box rules hiện chỉ bao phủ E2/E3/E6. E1/E4/E5/E7/E8 ghi `null` và `unmeasured_codes`; không coi là đã kiểm và không lỗi.

## Định dạng đầu ra

Một lô có thể có nhiều mục (mỗi ứng viên một mục). Không ưu tiên L-Z để che mất L-SIZE. Mỗi mục giữ evidence trực tiếp của quy tắc và `evidence.rules` chứa toàn bộ quy tắc. `status=screening_only` phân biệt cảnh báo với diagnosis cuối.

## Kết quả và kiểm lại

516 cờ trước sửa, 407 cờ sau sửa. Car lo4 nhân l/w/h 1,16; Car lo6 dz=-0,50 m. Hai box khác mỗi lô được xem để xác minh, xem `audit_log.csv` và `fix_log.csv`. Cảnh báo L-Z ở Cyclist lo1 và Pedestrian lo5 bị nhiễu bởi box bao cây; cảnh báo L-XY lo2 bị ảnh hưởng bởi điểm LiDAR chỉ ở mặt nhìn thấy. Không dùng các cờ này để sửa cả lô.

Không chạy bộ unit test trong lượt làm này. Đã chạy pipeline trên sáu lô, xuất báo cáo trước/sau và summary QC. Việc các lệnh chạy được không chứng minh nhãn đúng.

## Minh bạch AI và dữ liệu

Người dùng đã cho phép AI xem ảnh ngày 11/12/2026. AI xem 10 box T1, 18 box chọn sửa, 4 box khác xác minh và 60 box QC qua ảnh camera/LiDAR dựng cục bộ. Reviewer thực tế ghi `AI`, không ghi thay thành viên. Ảnh bằng chứng ở `local/visual/`, bị Git ignore; báo cáo public và PDF chỉ chứa số liệu/văn bản. Quyền người dùng cho phép xem ảnh không được trình bày thành xác nhận của Coach.

Bộ nhãn là tham chiếu tạm do AI hỗ trợ, có điểm còn bất định; không phải đáp án Coach hoặc ground truth được chuyên gia duyệt. E5 không thể được đo chỉ bằng QC các box sẵn có; E8 chưa được đánh giá đầy đủ.

## Sửa công cụ nền

`labkit/git_gate.py` nhận MSSV chữ-số như 2A202603293 nhất quán ở bảng thành viên, tên báo cáo và danh sách file được thêm sau khóa. Không bỏ kiểm tra thành viên thiếu/trùng. SDK được đồng bộ 2.84.0 và requirements pin 2.84.* để khớp server. Chưa tạo tag khóa/nộp.
