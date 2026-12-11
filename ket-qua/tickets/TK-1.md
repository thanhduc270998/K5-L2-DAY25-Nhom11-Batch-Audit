# TK-1 · Lo6: Car bị nâng độ cao đồng loạt; Cyclist còn lệch E2 sau sửa

- **Mã:** TK-1
- **Batch:** lo6
- **Người báo cáo:** P1 (xác minh vòng 3: P2; tổng hợp phiếu: P3)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** L-Z / E2
- **Hiện tượng:** Toàn bộ 128 box `Car` ở `lo6` bị nâng cao khỏi mặt đường trung vị `0,518 m` (`median_base_car = -1,230 m` so với mốc VF `-1,740 m`), và sau khi nhóm hạ riêng `Car`, mẫu QC tiếp tục phát hiện 3/9 box là `Cyclist` thật vẫn bị nâng cao `0,333–0,549 m`.
- **Bằng chứng:** `batch_report.json` (`batch_rule_base` cho `lo6`: `Car` lệch ground `+0,518 m`, `Cyclist` lệch ground `+0,555 m`), `audit_log.csv` dòng 17–19 (P1 soi 3 mẫu `Car` trước sửa đều lơ lửng) và dòng 22–23 (P2 xác minh 2 mẫu `Car` độc lập sau sửa bám sát mặt đường: đáy `-1,671 m` so ground `-1,738 m` và `-1,788 m` so ground `-1,778 m`), cùng `qc.csv` dòng 54, 55, 61 (P2 ghi nhận bánh xe hai bánh nằm hẳn dưới đáy box trên cam08/07, cam09/08 và cam03/01).
- **Ví dụ:** `Car` trước sửa: `s05f41:p1`, `s04f47:p8`, `s01f43:p19`; `Car` kiểm chéo sau sửa: `s05f41:p7`, `s04f47:p5`; `Cyclist` còn lệch `E2` ở QC: `s01f43:p23` (`+0,549 m`), `s01f56:p9` (`+0,400 m`), `s02f34:p28` (`+0,333 m`).
- **Tác động:** Ảnh hưởng trực tiếp 128 box `Car` và 59 box `Cyclist` trong `lo6`. Nếu `Release` khi chưa xử lý phần `Cyclist`, box lơ lửng sẽ làm sai ước lượng chiều cao tiếp đất và khoảng cách chân bánh xe.
- **Đề nghị:** Kiểm tra lại khâu xuất tọa độ `z` / mốc mặt đất ở pipeline sinh nhãn cho `lo6`; xác minh mẫu `Cyclist` và `Pedestrian` trước khi áp dụng phép hạ `z` bổ sung, sau đó rút và chấm lại mẫu QC mới trên hình học mới.
- **Đã làm:** Đã áp dụng `dz = -0,50 m` cho 128 `Car` trong `ket-qua/lo6_fixed.json` (`median_base_minus_ground_car` giảm từ `0,518 m` xuống `0,018 m`), giữ nguyên các class khác và chuyển `lo6` sang trạng thái `Rework`.
