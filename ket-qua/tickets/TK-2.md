# TK-2 · Lo4: Car bị co kích thước đồng loạt dưới Bảng 4.3

- **Mã:** TK-2
- **Batch:** lo4
- **Người báo cáo:** P4 (xác minh vòng 3: P5; tổng hợp phiếu: P3)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** L-SIZE / E3
- **Hiện tượng:** Cả 135 box `Car` trong `lo4` đều bị co nhỏ cả ba chiều so với thân xe thật, với trung vị dài/rộng/cao chỉ đạt `3,540 / 1,486 / 1,274 m` và `0/135` (`0,0%`) box lọt trọn Bảng 4.3.
- **Bằng chứng:** `batch_report.json` (`batch_rule_size` của `lo4` so với 5 lô còn lại có `inside_table_share_car` từ `50,8%` đến `69,1%`), `audit_log.csv` dòng 11–13 (P4 mở 3 mẫu `Car` đều thấy cụm điểm mái và đầu xe tràn ra ngoài khung), `fix_log.csv` dòng 2 và `audit_log.csv` dòng 20–21 (P5 kiểm chéo 2 box độc lập sau sửa thấy khung ôm sát mái và đáy xe hơn).
- **Ví dụ:** Mẫu vòng 2: `s04f07:p6`, `s05f09:p5`, `s04f27:p7`; mẫu xác minh vòng 3: `s03f52:p31`, `s04f27:p2`; mẫu lỗi lẻ còn sót khi QC: `s04f27:p1` (`E7`, box lùi sau đầu xe > 0,3 m) và `s04f27:p4` (`E3` nhẹ, dài `3,54 m`).
- **Tác động:** Ảnh hưởng toàn bộ 135 box `Car` của `lo4`. Nếu giữ nguyên pre-label gốc, kích thước xe bị thu hẹp làm cắt mất đầu/đuôi xe và sai biên an toàn khi huấn luyện.
- **Đề nghị:** Kiểm tra lại tham số chuẩn hóa kích thước đầu ra của model hoặc bước hậu xử lý sinh `lo4`, đồng thời dọn nhóm box ma `E6` (`4/9` mẫu QC) và chỉnh tay các box lệch biên cục bộ như `s04f27:p1`.
- **Đã làm:** Đã nhân hệ số `1,16` cho `l/w/h` (giữ nguyên tâm) của 135 `Car` trong `ket-qua/lo4_fixed.json`, đưa trung vị lên `4,106 / 1,724 / 1,478 m` và tỷ lệ lọt Bảng 4.3 từ `0,0%` lên `52,6%` (`batch_report_sau_sua.json`). Lô vẫn đặt `Rework` vì QC còn `E6` `4/9`.
