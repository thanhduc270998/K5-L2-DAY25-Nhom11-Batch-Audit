# TK-2 · Lo4: Car co kích thước đồng loạt

- Người đánh giá: AI; mã E3, mức `chinh`, phạm vi 135 Car lo4.
- Trước sửa: median l/w/h 3,540/1,486/1,274 m, 0/135 Car trọn Bảng 4.3.
- Mẫu: s04f07:p6, s05f09:p5, s04f27:p7; điểm mái/đầu xe vượt ra ngoài box và camera xác nhận xe thật.
- Sửa: nhân l/w/h 1,16, giữ tâm; không áp dụng cho Cyclist/Pedestrian. Median sau 4,106/1,724/1,478 m; tỷ lệ trong bảng 0,533.
- Kiểm hai box khác: s03f52:p31 và s04f27:p2, mái và đáy phù hợp hơn sau sửa.
- QC vẫn có E6 4/9 và E7 ở s04f27:p1; không mở rộng kết luận “kích thước đã cải thiện” thành “lô sạch”.
- Quyết định: Rework để loại box ma và sửa lỗi lẻ. Chưa có xác nhận người hoặc Coach.
- Bằng chứng: lo4_fixed.json, fix_log.csv, batch_report_sau_sua.json, qc.csv; ảnh giữ local/visual/.
