# TK-3 · Cả 6 lô: Model sinh nhiều box ma (E6) trên cây và bụi cây có mật độ điểm cao

- **Mã:** TK-3
- **Batch:** lo1, lo2, lo3, lo4, lo5, lo6
- **Người báo cáo:** P3 (tổng hợp từ vòng 2 của P2, P3, P5 và kết quả QC của P1–P5)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Lỗi dự đoán nhầm cây, bụi cây và cọc ven đường thành `Cyclist`, `Pedestrian` hoặc `Car` lặp lại xuyên suốt cả 6 lô, chiếm `30%–44,4%` mẫu QC mỗi lô (`lo1` 4/10, `lo2` 3/10, `lo3` 3/10, `lo4` 4/9, `lo5` 4/12, `lo6` 4/9).
- **Bằng chứng:** `audit_log.csv` dòng 2–4 (`lo1`, P2 soi 3/3 mẫu `Cyclist` là bụi cây, riêng `s01f29:p37` có tới 434 điểm LiDAR), dòng 10 (`lo3`, P3 soi `s03f45:p3` là cây), dòng 14–16 (`lo5`, P5 soi 3/3 mẫu `Pedestrian` là thân cây), và `qc.csv` (22/60 mẫu QC trên cả 6 lô dính mã `E6` mức `chinh`).
- **Ví dụ:** `lo1` `s01f29:p37` (`Cyclist`, 434 điểm), `lo1` `s03f49:p21` (`Cyclist`), `lo2` `s05f28:p19` (`Cyclist` trên cọc trước tủ kỹ thuật), `lo3` `s05f12:p3` (`Car` trên dải cây phân cách), `lo5` `s01f40:p29` (`Pedestrian` trên thân cây), `lo6` `s01f56:p32` (`Cyclist` trên cây và cọc chống cây).
- **Tác động:** Ngoài việc làm ô nhiễm tập nhãn nếu `Release`, các box cây nằm lơ lửng trên mặt đường còn kéo lệch thống kê trung vị độ cao (`L-Z` nhầm ở `lo1` và `lo5`) và gây nhiễu chỉ số hướng `L-YAW` (`lo3`). Do box trên cây có hàng trăm điểm, quy tắc lọc `< 5 điểm` không thể bắt hết.
- **Đề nghị:** Đội model bổ sung hard negatives là cây xanh, bụi cây, cọc/hàng rào ven đường trong tập huấn luyện và đánh giá lại precision theo class × khoảng cách; ở khâu gán nhãn cần rà đối chiếu camera để xóa box ma thay vì áp dụng phép biến đổi hình học cả class.
- **Đã làm:** Nhóm không áp dụng dịch `z` hay xoay `yaw` hàng loạt ở các lô bị nhiễu cây (`lo1`, `lo3`, `lo5`), không xóa mù các box chưa mở kiểm, và đưa `lo1`, `lo4`, `lo5`, `lo6` về `Rework` (`lo2`, `lo3` giữ `Hold`). Riêng mẫu `lo6` `s01f43:p4` bị xe xanh che trên cam05/06 được đánh dấu kiểm kỹ lại khi rework.
