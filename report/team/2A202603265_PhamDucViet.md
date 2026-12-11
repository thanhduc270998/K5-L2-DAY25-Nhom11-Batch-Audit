# Báo cáo cá nhân · Phạm Đức Việt · 2A202603265

**Bản AI soạn từ hồ sơ nhóm, chờ thành viên đọc/xác nhận. Không phải lời chứng thành viên đã tự soi box.**

Mã vai: P1. Phân công dự kiến: kế hoạch và luật quyết định. Người dùng nhận làm tập trung; reviewer trong nhật ký là AI. Chưa có xác nhận phần việc cá nhân thực tế hoặc luân phiên đúng đề.

## Phiếu quan sát tham khảo

| Phần                  | Kết quả trong hồ sơ nhóm                    | Bằng chứng / giới hạn                                 |
| --------------------- | ------------------------------------------- | ----------------------------------------------------- |
| T1                    | Frame thay thế s03f21: công 0,5 / 6,8 / 7,3 | Đã đổi hệ trục v1; xem 10 box, chưa thực hành UI CVAT |
| Vòng 1                | 6 lô có ít nhất một cờ sàng lọc             | batch_report.json; không đồng nghĩa 6 lô hỏng         |
| Vòng 2                | 18 box được AI xem; sửa Car lo4/lo6         | audit_log.csv và fix_log.csv                          |
| Vòng 3                | 2 box khác cho mỗi phép sửa, tổng 4         | Lo4 s03f52:p31, s04f27:p2; lo6 s05f41:p7, s04f47:p5   |
| Cảnh báo có thể nhầm  | L-Z lo1 và lo5 bị nhiễu cây                 | Camera cho thấy box ma; không dịch z hàng loạt        |
| Điều thay đổi sau ảnh | Nhiều điểm trong box không bảo đảm vật thật | lo1 s01f29:p37 có 434 điểm nhưng bao cây              |

Chưa có phản tư cá nhân sau T7: người dùng cho biết không có đáp án Coach. Thành viên cần tự bổ sung điều đã học/đổi quyết định; không ghi lùi thời điểm.

## Exit ticket · bản trả lời kỹ thuật để thành viên rà lại

1. **Lỗi cả lô và lỗi một box:** L-SIZE Car lo4 lặp ở 135 box, tỷ lệ trọn Bảng 4.3 là 0/135 và ba mẫu xe thật đều bị co nhỏ. Một box Car bao cây là E6; E6 xuất hiện ở nhiều lô không tự chứng minh cả lô đã chịu cùng phép biến đổi.
2. **Giữ hay hoàn tác phép sửa:** Car lo6 có median base−ground 0,518 → 0,018 m sau dz=-0,50 m. Hai box khác s05f41:p7 và s04f47:p5 có đáy gần ground hơn. Giữ phép sửa trong phạm vi Car; nếu chỉ số xấu hơn hoặc hai mẫu độc lập mâu thuẫn thì hoàn tác. QC còn E2 Cyclist nên lô vẫn Rework.
3. **Chỉ còn 7 box QC:** kiểm cả 7, chọn Hold, ghi `qc_shortfall` trong diagnosis.json, số thực tế và seed trong decision.md; giữ Hold đến nộp. Không tạo thêm box giả để đủ mẫu .
