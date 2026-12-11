# Báo cáo cá nhân - Phạm Đức Việt (2A202603265)

Vai trò trong nhóm: P1 (Nhóm 11 - L2).
Mình phụ trách viết kế hoạch kiểm định (`audit_plan.md`), làm phần đo mốc T1 trên frame s03f21 (`prelabel_report.md`), thống nhất mã lỗi/luật quyết định và phân tích nguyên nhân gốc.

## Quá trình làm các chặng

- T1 (frame s03f21): Chạy lại PointPillars Day 14 ra 31 box, quy đổi bản Day 24 v1 về đúng hệ trục KITTI rồi mở rà 10 box đầu theo pp_id. Trong 10 box này có 9 box xe thật bám ổn, riêng pp_id=1 nhìn BEV tưởng khớp nhưng bật cam03 với cam01 lên thấy đuôi xe mà mũi tên lại quay ngược 180 độ nên phải xoay yaw +pi. So với bản v1 thì sửa từ pre-label tốn 6.8 công so với vẽ mới 16 công (đỡ được 57.5%). Gần xe trắng pp_id=8 còn có người kéo vali bị model bỏ sót.
- Vòng 1 (đọc báo cáo lo1, lo2): lo1 bị script báo L-Z ở Cyclist (đáy lệch mốc +0.377m, lệch ground +0.209m), còn lo2 báo L-XY ở Car (độ lệch vector trung vị 0.465m). Mình note lại để Nga (P2) sang vòng 2 mở mẫu kèm camera kiểm chứng, không chốt vội.
- Vòng 2 (mở box và sửa lo6): Mở 3 box Car khác frame là s05f41:p1, s04f47:p8 và s01f43:p19. Cả 3 xe đều bị nhấc đáy lên khỏi mặt đường tầm nửa mét, khớp với số median base - ground = +0.518m của script. Mình chốt hạ dz = -0.50m cho 128 box Car ra file `lo6_fixed.json`, không sửa Cyclist hay Pedestrian vì lúc đó chưa mở mẫu kiểm cho hai class này.
- Vòng 3 & QC (lo5): Bên lo5 vòng 2 Thái Đức (P5) mở 3 mẫu Pedestrian đều ra thân cây nên nhóm giữ nguyên file gốc. Sang T6 mình chấm 12 box QC của lo5 thì dính 4 box ma trên cây/hàng rào (E6), 1 box Car lệch ngang ra khoảng trống (s02f33:p2, E7) và 1 box Car cao hơn mặt đường 0.337m (s05f19:p16, E2).

Điều còn tiếc sau khi làm xong: lúc làm vòng 2 ở lo6 mình cẩn thận chỉ sửa riêng Car, nhưng ngân sách cả nhóm lúc đó vẫn còn dư 8 lượt. Đến khi sang T6 chấm QC mới lộ ra 3/9 mẫu Cyclist của lo6 cũng bị nhấc cao 0.33-0.55m. Lẽ ra vòng 2 nên lấy thêm 2-3 lượt dự phòng mở luôn Cyclist ở lo6 thì đỡ phải đẩy cả lô sang Rework vì thiếu bước sửa đó.

## Exit ticket

1. Lỗi cả lô khác lỗi một box ở chỗ lỗi một box chỉ là sai lẻ tẻ trên từng đối tượng riêng (như ở lo5 có box s02f33:p2 bị lệch ngang hay mấy box ma đặt lên bụi cây), không có công thức hình học chung nào sửa một lần là hết được. Còn lỗi cả lô thì lặp đồng loạt theo cùng một chiều trên cả một class và lệch hẳn so với mặt bằng các lô còn lại. Ví dụ ở lo6, lỗi L-Z xảy ra trên cả 128 box Car với trung vị base - ground = +0.518m (trong khi 5 lô kia chỉ quanh 0.05m đến 0.14m), mở 3 mẫu đều thấy lơ lửng tầm 0.5m; ai chạy lại `batch_checks.py` và soi 2-3 xe bất kỳ của lo6 đều kiểm chứng lại được.

2. Sau khi chạy phép sửa, muốn giữ hay hoàn tác phải dựa vào cả hai thứ: chỉ số toàn class phải kéo sát về vùng chuẩn và phải mở kiểm chéo trên ít nhất 2 box khác với mấy box ban đầu dùng để đo tham số. Như ở lo6, sau khi hạ dz = -0.50m cho Car thì median base - ground giảm từ 0.518m xuống còn 0.018m, sang vòng 3 kiểm 2 box mới là s05f41:p7 (đáy -1.671m vs ground -1.738m) và s04f47:p5 (-1.788m vs -1.778m) đều chạm đất ổn nên giữ lại `lo6_fixed.json`. Nếu chỉ số xấu hơn hoặc hai box kiểm chéo bị chìm đất/lệch ngược thì hoàn tác ngay.

3. Nếu sau sửa lô chỉ còn đúng 7 box đủ điều kiện QC (dưới mốc tối thiểu 8 box/lô) thì nhóm kiểm hết cả 7 box đó, chốt quyết định Hold và giữ nguyên Hold tới lúc nộp, tuyệt đối không vẽ thêm box cho đủ số. Phần giải thích thiếu mẫu ghi vào trường `qc_shortfall` trong `ket-qua/diagnosis.json`, đồng thời ghi rõ số box thực tế và seed QC trong `ket-qua/decision.md`.
