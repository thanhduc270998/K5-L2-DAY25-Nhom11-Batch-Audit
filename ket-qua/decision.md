# Quyết định cho sáu lô · Nhóm 11

**Bản tham chiếu AI, chưa có xác nhận độc lập của người hoặc Coach.** Người dùng cho phép dùng ảnh trong phiên làm việc ngày 11/12/2026. `reviewer=AI` là người đánh giá kỹ thuật thực tế; không gán các lượt này cho P1–P5.

Seed QC: `random.seed("11")`. Rút sau khi giữ hai phép sửa Car lo4/lo6:

```sh
python scripts/qc_sample.py draw data --group 11 --fixed ket-qua --out ket-qua/qc.csv
python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua
```

Đã đánh giá 60 box (10, 10, 10, 9, 12, 9 theo lo1–lo6). Mỗi dòng gắn checksum của file nhãn cuối. Không sửa geometry sau lần rút này. `OK` chỉ là không phát hiện lỗi rõ trong góc nhìn đã xem; chưa đo đầy đủ E5/E8 và không bảo đảm nhãn chuẩn.

| Lô | Quyết định | Lỗi lô đã xác nhận trên mẫu | QC n | chinh | nang | Nguyên nhân | Giải thích |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lo1 | Rework | L-NONE | 10 | 4 | 0 | model | QC E6 4/10; lỗi box ma kiểu model, chưa xác nhận phép dịch z chung. |
| lo2 | Hold | L-NONE | 10 | 5 | 0 | quy trình | QC E6 3/10, tổng lỗi chính 5/10; gợi ý máy Release nhưng giữ Hold để rà taxonomy Bus và che khuất. Chưa xác nhận L-XY. |
| lo3 | Hold | L-NONE | 10 | 5 | 0 | quy trình | QC E6 3/10 và E4 2/10; chưa xác nhận L-YAW bằng hướng vật thật. Giữ Hold để tránh xoay hàng loạt theo xe lân cận. |
| lo4 | Rework | L-SIZE | 9 | 6 | 0 | model | Đã sửa L-SIZE Car; QC E6 4/9 vẫn lặp lại. Cần làm sạch lỗi model dù kích thước cải thiện. |
| lo5 | Rework | L-NONE | 12 | 6 | 0 | model | QC E6 4/12; mẫu Pedestrian trước sửa là cây. Không áp dụng dịch z hay scale chung. |
| lo6 | Rework | L-Z | 9 | 7 | 0 | model | Đã hạ Car 0,50 m; QC còn E2 trên Cyclist 3/9 và E6 4/9. Một E6 độ tin cậy thấp; bỏ mẫu đó vẫn còn E6 3/8 >30%. |

## Luật quyết định

Giữ ngưỡng gợi ý: cùng mã lỗi chính/nặng lặp >30% mẫu thì Rework; mẫu thiếu hoặc chưa giải được bằng chứng thì Hold. Lo2/lo3 có gợi ý tự động Release nhưng quyết định ban đầu là Hold vì tổng lỗi chính 50% và bất định còn nêu trong bảng. Đây là lựa chọn trước khóa, không phải đổi quyết định sau phản biện.

`flag/type` mô tả lỗi hàng loạt được xác nhận trên mẫu trước sửa; `verdict` đánh giá trạng thái file cuối sau QC. Vì vậy lo4 vẫn ghi L-SIZE dù đã sửa, và lo1/lo5 có thể Rework do lỗi model lặp lại mà không khẳng định có phép biến đổi hình học chung.

Lo6 chưa sửa Cyclist/Pedestrian: mẫu QC phát hiện E2 còn lại. Đưa lô về Rework thay vì mở rộng phép sửa ngoài phạm vi đã xác minh. Một mẫu bị che có E6 tạm thời, phải được người rà lại trước khi dùng làm nhãn chuẩn. Không được coi 60 nhãn QC là ground truth của toàn bộ 1.092 box.

## Giới hạn quy trình

Chưa có T7/đáp án Coach theo thông tin người dùng; không tự tạo đáp án để chấm chính mình. Các lượt kiểm do AI thực hiện trên ảnh và LiDAR dựng cục bộ, không phải ba người luân phiên trong CVAT. Không khai báo đã đạt yêu cầu luân phiên hoặc QC độc lập của lớp.
