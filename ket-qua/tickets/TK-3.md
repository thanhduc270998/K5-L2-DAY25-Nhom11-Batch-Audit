# TK-3 · Nhiều lô: box ma trên cây, cây bị nhận thành Cyclist/Pedestrian/Car

- Người đánh giá: AI; mã E6, mức `chinh`, lỗi model chung, không tự gán một phép sửa hình học cả lô.
- Trước sửa: lo1 s01f29:p37, s03f49:p21, s05f39:p23 đều là Cyclist bao cây; lo5 s01f40:p29, s01f18:p21, s02f33:p18 là Pedestrian bao thân cây.
- QC: E6 4/10 lo1, 3/10 lo2, 3/10 lo3, 4/9 lo4, 4/12 lo5, 4/9 lo6. Một E6 lo6 độ tin cậy thấp vì bị che; phải rà lại.
- Nhiều box ma có hàng trăm điểm; ví dụ lo1 s01f29:p37 có 434 điểm. Luật <5 điểm không thể bắt hết false positive dạng cây.
- Tác động: làm sai median đáy/kích thước và cảnh báo yaw của Cyclist; không hạ z hoặc xoay box cây để làm đẹp chỉ số.
- Đề xuất: rà camera theo class trước khi sửa hình học; bổ sung hard negatives cây/cọc, so độ chính xác theo class/khoảng cách. Đánh giá lại trên tập độc lập, không dùng chính 60 mẫu này làm ground truth đánh giá model.
- Trạng thái: đã có quan sát AI và số liệu QC; chưa xóa hàng loạt các box chưa xem, chưa được người xác nhận.
