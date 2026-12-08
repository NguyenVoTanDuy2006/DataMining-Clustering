# Kiểm tra lại 09-09 và tổng hợp 09-04

- 09-09: Kiểm tra lại 20 đối chứng Full ở SHA 9baadcb (10 ACM trong acm_full_controls.csv, 10 Wiki trong wiki_e1.csv). Hai bảng AB1 và AB2 đều có 20 cặp, khớp run key Full, seed, checksum, commit, p/k, solver, n_init, graph normalization và ba metric phía Full. ACM dùng lại đối chứng ghép với các run AB1/AB2 gốc. AB3 có hồ sơ ghép cặp riêng.
- 09-04: 120 lượt final E1 ở SHA 9baadcb, đủ 10 seed cho từng tổ hợp của 3 dataset và 4 phương pháp. CSV kèm 36 dòng đối chiếu Table 3, dùng độ lệch chuẩn tổng thể (ddof=0), chênh lệch điểm phần trăm và sai lệch tương đối tuyệt đối. Không gộp run của tác giả.
- Tổng hợp CSV chạy bằng Python chuẩn. Notebook 01 đã có logic tổng hợp tương ứng. Run All trên Colab vẫn thuộc bước nghiệm thu riêng.
