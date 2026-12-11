# TK-1 · Lo6: Car nâng cao; Cyclist còn E2 sau sửa

- Người đánh giá: AI; mức `chinh`, mã E2, phạm vi Car lo6 đã sửa, Cyclist cần xử lý tiếp.
- Mẫu trước sửa: s05f41:p1, s04f47:p8, s01f43:p19. Cả 3 có mái/đáy box nâng so silhouette LiDAR và xe trên camera.
- Sửa: dz=-0,50 m cho 128 Car, giữ các class khác. Median base−ground Car 0,518 → 0,018 m.
- Xác minh trên hai box khác: s05f41:p7, s04f47:p5; đáy sau sửa lần lượt -1,671/-1,788 m, ground -1,738/-1,778 m.
- QC phát hiện Cyclist s01f43:p23 vẫn cao 0,549 m; s01f56:p9 cao 0,400 m; s02f34:p28 cao 0,333 m. Camera có người/xe thật và bánh nằm dưới box.
- Quyết định: Rework; cần đo và sửa Cyclist rồi rút/chấm QC lại. Không dùng QC cũ cho geometry mới.
- Nguyên nhân làm việc: model/nhãn, chưa có đáp án Coach để xác định chắc.
- Bằng chứng: audit_log.csv, fix_log.csv, qc.csv, batch_report_sau_sua.json; ảnh riêng local/visual/lo6_*.jpg, không đưa ảnh lên fork.
