# Đăng ký SAGSC và phạm vi triển khai

Ngày cập nhật hồ sơ: 08/11/2026. Ngày đăng ký thực tế chưa được cung cấp.

## Trạng thái đăng ký và tư vấn

- Bài báo: *Scalable Attributed-Graph Subspace Clustering* (SAGSC), AAAI 2023, theo kế hoạch dự án.
- PDF đã có tại [`paper/paper.pdf`](../../paper/paper.pdf).
- Đăng ký: **đã đăng ký**, theo thông tin thành viên nhóm cung cấp trong cuộc trao đổi ngày cập nhật hồ sơ.
- Mentor: nhóm đã trao đổi; theo thông tin được cung cấp, mentor có vẻ đánh giá bài phù hợp để nhóm triển khai. Đây là nhận định tư vấn ban đầu.
- Xác nhận chính thức của giảng viên: chưa được cung cấp trong hồ sơ; không suy ra từ nhận xét của mentor.
- Khang (TV1) phụ trách lưu bằng chứng đăng ký và phản hồi liên quan. Chưa có link hoặc tệp bằng chứng đính kèm; cần bổ sung ngày đăng ký, kênh đăng ký và đường dẫn bằng chứng.

Nguồn cập nhật hiện tại là lời xác nhận của thành viên nhóm: “tôi đã đăng kí bài báo này và hỏi mentor có vẻ bài báo này phù hợp để tôi và nhóm triển khai”.

## Phạm vi kế hoạch cập nhật và phân công

Theo yêu cầu cập nhật kế hoạch trong cuộc trao đổi ngày 08/11/2026, E3 được mở rộng thành ba ablation AB1–AB3 đã mô tả trong [tài liệu nghiên cứu ablation](ablation_study-research.md). Phạm vi dưới đây được đồng bộ với [kế hoạch thực hiện](../clustering_plan.md). Đây là phạm vi kế hoạch cập nhật; chưa có bằng chứng cả Khang, Trung và Duy cùng xác nhận khối lượng này, và chưa phải trạng thái hoàn thành thực nghiệm.

| Mã | Phạm vi theo kế hoạch | Phụ trách chính |
| --- | --- | --- |
| E1 — Chất lượng | ACM, DBLP, Wiki; SAGSC, K-Means trên đặc trưng, Spectral Clustering trên đồ thị, SGC + K-Means; 10 seed/cấu hình; ACC/NMI/ARI trung bình ± độ lệch chuẩn; đối chiếu Table 3 | Khang |
| E2 — Runtime | Bốn phương pháp và ba dataset của E1; cùng máy và giao thức đo; phân tích runtime thu từ E1; đối chiếu phạm vi tương ứng Table 5 | Trung |
| E3 — Ba ablation | ACM và Wiki; AB1 bỏ kernel bias, AB2 bỏ chuẩn hóa degree affinity, AB3 thay symmetric bằng random-walk normalization; từng biến thể so riêng với SAGSC đầy đủ; 10 seed/cấu hình; ACC/NMI/ARI | Duy; Khang hỗ trợ graph/model và kiểm tra chéo |
| E4 — Cora | SAGSC và ba baseline của E1; 10 seed; cố định `p=2`, `k=7`; không chọn p bằng nhãn; đánh giá ACC/NMI/ARI | Trung |

Giao thức chung theo kế hoạch: seed 0–9; E1 dùng p=2 cho ACM/DBLP và p=4 cho Wiki; SGC dùng cùng p với SAGSC. Runtime đo từ dữ liệu trong RAM đến nhãn cụm, gồm xử lý riêng của phương pháp, loại đọc/ghi file, tính metric và upload W&B; cùng máy, số luồng và quy tắc warm-up. Cấu hình chi tiết tiếp tục được đặc tả trong các task cấu hình và giao thức runtime.

### Thiết kế E3 và đầu ra

Quy ước $Q=\Phi_b(U)\in\mathbb{R}^{n\times m}$, $M=QQ^\top$, $D_M=\operatorname{diag}(M\mathbf{1}_n)$ và $D_A=\operatorname{diag}(\widehat{A}\mathbf{1}_n)$. Degree affinity $D_M$ khác degree đồ thị đầu vào $D_A$.

| Ablation | Full SAGSC | Biến thể đối chiếu | Notebook dự kiến |
| --- | --- | --- | --- |
| AB1 — Kernel bias | $b=1/\sqrt{2}$ | $b=0$, giữ quadratic kernel | `03_kernel_ablation.py` |
| AB2 — Affinity degree normalization | Spectral SVD trên $D_M^{-1/2}Q$ | Spectral SVD trên $Q$ | `05_affinity_normalization_ablation.py` |
| AB3 — Graph normalization | $S_{\mathrm{sym}}=D_A^{-1/2}\widehat{A}D_A^{-1/2}$ | $S_{\mathrm{rw}}=D_A^{-1}\widehat{A}$ | `06_graph_normalization_ablation.py` |

Mỗi phép đối chiếu chỉ thay một thành phần. Giữ cùng dataset/checksum, self-loop, $p$, $k$, seed, solver và cấu hình clustering; tính lại các đại lượng phụ thuộc thành phần đã thay. Dùng cùng ký hiệu bias $b$ với tài liệu ablation. Mỗi notebook có câu hỏi, giả thuyết, bảng ba metric và chênh lệch theo seed, hình và kết luận kể cả khi giả thuyết không được ủng hộ. Tổng cộng có sáu notebook cho E1, E2, ba ablation E3 và E4.

### Khối lượng và phối hợp

- E3 gồm 4 cấu hình × 2 dataset × 10 seed = **80 run**: Full, NoBias, NoAffinityNorm và RandomWalk. Cùng 20 run Full được dùng làm đối chứng cho ba ablation.
- Nếu 20 run Full từ E1 khớp hoàn toàn cấu hình và giao thức, giữ ID nguồn và chạy thêm **60 run** E3; không đếm lại Full như các quan sát độc lập mới.
- Tổng dự kiến toàn dự án: E1 120 + E3 thêm 60 + E4 40 = **220 run riêng biệt** khi tái sử dụng hợp lệ. E2 phân tích runtime từ E1; pilot, warm-up và chạy code gốc để đối chiếu tính riêng.
- Duy chủ trì thiết kế, chạy và phân tích cả ba ablation. Khang hỗ trợ toán tử graph/model cho AB3, bảo đảm cấu hình Full khớp E1 và review E3. Trung phối hợp cấu hình, dữ liệu, metric và tracking.
- Chốt interface/config trước 13/11; kiểm tra và pilot trước 20/11; hoàn thành E3 trước 25/11; khóa số liệu trước 27/11 theo kế hoạch. Nếu không tái sử dụng được 20 run Full E1, phải chạy thêm đối chứng và tổng riêng biệt tăng lên **240 run**.

## Việc còn lại để nghiệm thu task

- [x] Ghi nhận nhóm đã đăng ký bài theo thông tin được cung cấp.
- [x] Có tệp PDF tại đường dẫn yêu cầu.
- [x] Ghi lại nhận xét ban đầu của mentor.
- [ ] Khang bổ sung ngày, kênh và bằng chứng đăng ký; lưu xác nhận chính thức của giảng viên khi có.
- [x] Cập nhật phạm vi kế hoạch E3 thành AB1–AB3, notebook, khối lượng run và trách nhiệm phối hợp.
- [ ] Cả ba xác nhận phạm vi E1–E4 đã cập nhật, sáu notebook và khối lượng 220 run dự kiến; ghi ngày và bằng chứng xác nhận vào hồ sơ này.
- [ ] Trung kiểm tra chéo hồ sơ theo kế hoạch dự án.
