# Ghi chú đọc bài báo SAGSC — Trung (TV2)

Ngày: 2026-12-07 · Task `04-01`, `04-07`, `04-08`, `04-09`
Nguồn: Fettal, Labiod, Nadif (AAAI 2023), *Scalable Attributed-Graph Subspace Clustering*, tr. 7559–7567 ([paper.pdf](../../paper/paper.pdf)).

---

## 1. Tóm tắt toàn bài theo góc nhìn dữ liệu, đánh giá và khả năng mở rộng

SAGSC giải bài toán phân cụm nút trên đồ thị có thuộc tính $G = (V, E, X)$ với $|V| = n$, đặc trưng $X \in \mathbb{R}^{n \times d}$ và số cụm biết trước $k$. Các phương pháp subspace clustering truyền thống (LSR, EnSC, SSC-OMP) bị nghẽn ở bộ nhớ $O(n^2)$ và thời gian $O(n^2 k)$ vì phải dựng tường minh ma trận hệ số $C \in \mathbb{R}^{n \times n}$ và ma trận affinity $M \in \mathbb{R}^{n \times n}$.

SAGSC phá vỡ nút thắt $O(n^2)$ bằng bốn bước liên tiếp:
1. **Lan truyền đặc trưng đồ thị**: $H = S^p X$ với $S = D_A^{-1/2}(A + I)D_A^{-1/2}$, tính lặp trên ma trận thưa để tránh làm dày $S^p$.
2. **Tự biểu diễn hạng thấp (implicit $C$)**: tìm $U \in \mathbb{R}^{n \times k}$ trực chuẩn sao cho $C = UU^\top$ tối thiểu hóa $\|H - UU^\top H\|_F^2$ bằng truncated SVD của $H$, không bao giờ dựng $C$.
3. **Affinity không âm ngầm qua kernel bậc hai**: ánh xạ từng hàng của $U$ bằng $\Phi_b : \mathbb{R}^k \to \mathbb{R}^m$ với $m = \binom{k+2}{2} = \frac{(k+2)(k+1)}{2}$ để $M = QQ^\top = (UU^\top + b)^{\circ 2}$ không âm, đối xứng, nửa xác định dương mà không dựng $M$.
4. **Spectral clustering ngầm & K-Means**: tính bậc $d_M = Q(Q^\top \mathbf{1})$, chuẩn hóa trái $\hat Q = D_M^{-1/2} Q$, lấy các vector kỳ dị trái thứ $2 \dots k+1$ của $\hat Q$ thành $Z \in \mathbb{R}^{n \times k}$, rồi chạy K-Means trên các hàng của $Z$.

---

## 2. K-Means và các độ đo đánh giá phân cụm (`04-07`)

### K-Means rời rạc hóa embedding
- Paper chỉ nêu "performing a clustering of the rows of $Z$" (Algorithm 1) và không nêu rõ siêu tham số K-Means (`n_init`, `max_iter`, `tol`, `init`).
- Nhóm chốt cấu hình thống nhất (DL-13) cho SAGSC và hai baseline K-Means / SGC+K-Means:
  `KMeans(n_clusters=k, n_init=20, init="k-means++", max_iter=300, tol=1e-4, algorithm="lloyd", random_state=seed)`.
- Dùng cùng cấu hình K-Means giữa SAGSC, K-Means($X$) và SGC+K-Means($A, X$) giúp loại nhiễu do khác biệt khởi tạo khi so sánh chất lượng lẫn thời gian chạy.

### Ba độ đo bắt buộc (DL-14)
1. **Clustering Accuracy (ACC / CA)**:
   $$\mathrm{ACC}(y, \hat y) = \max_{\sigma \in \mathcal{P}_k} \frac{1}{n} \sum_{i=1}^n \mathbb{I}\!\left(y_i = \sigma(\hat y_i)\right)$$
   Tìm ánh xạ song ánh tối ưu $\sigma$ giữa nhãn dự đoán và nhãn thật bằng thuật toán **Hungarian** (`scipy.optimize.linear_sum_assignment` trên ma trận chi phí âm của contingency matrix). Lưu ý xử lý đúng trường hợp số cụm dự đoán ít hơn $k$ (cụm rỗng) bằng cách dựng ma trận vuông kích thước $\max(k_{\text{true}}, k_{\text{pred}})$.
2. **Normalized Mutual Information (NMI)** (Strehl & Ghosh, 2002):
   $$\mathrm{NMI}(y, \hat y) = \frac{2 I(y; \hat y)}{H(y) + H(\hat y)}$$
   Cài đặt bằng `sklearn.metrics.normalized_mutual_info_score(..., average_method="arithmetic")`.
3. **Adjusted Rand Index (ARI)** (Hubert & Arabie, 1985):
   Hiệu chỉnh Rand Index theo kỳ vọng ngẫu nhiên, nhận giá trị trong $[-1, 1]$ (trùng khớp hoàn toàn bằng 1, phân cụm ngẫu nhiên gần 0). Cài đặt bằng `sklearn.metrics.adjusted_rand_score`.
- Quy ước lưu trữ: lưu số thực thang $[0, 1]$ (ARI có thể âm) trong file raw/JSON; khi đưa lên bảng báo cáo nhân 100 để khớp định dạng phần trăm của Table 3 trong paper.

---

## 3. Phân tích Space Complexity (`04-08`)

Bảng 1 của paper báo cáo độ phức tạp bộ nhớ của SAGSC là **$O(n(k + d + m))$**, thấp hơn hẳn $O(n^2)$ của các mô hình subspace clustering cổ điển (LSR, EnSC, SSC-OMP). Chi tiết từng cấu trúc dữ liệu trong cài đặt thực tế của nhóm:

| Giai đoạn | Cấu trúc dữ liệu chính | Kích thước bộ nhớ | Ghi chú triển khai |
| --- | --- | --- | --- |
| Đồ thị đầu vào & toán tử $S$ | CSR thưa $A$, $\hat A$, $S$ và vector bậc $d_A$ | $O(\lvert E \rvert + n)$ | Paper bỏ qua hạng tử $O(\lvert E \rvert)$ trong bảng tóm tắt khi xét đồ thị thưa, nhưng trên DBLP ($\lvert E \rvert \approx 2.5 \times 10^6$) đây là phần đáng kể (~20–40 MB CSR `float64`). |
| Đặc trưng & lan truyền | $X$, $H \in \mathbb{R}^{n \times d}$ | $O(nd)$ | Nhân lặp $H \leftarrow S H$ chỉ giữ hai ma trận dense $n \times d$, không dựng $S^p$. |
| Truncated SVD | $U \in \mathbb{R}^{n \times k}$ và không gian Krylov/Lanczos | $O(nk)$ (+ không gian làm việc của solver) | Không dựng $C = UU^\top \in \mathbb{R}^{n \times n}$. |
| Quadratic feature map & độ bậc | $Q, \hat Q \in \mathbb{R}^{n \times m}$, $r = Q^\top \mathbf{1} \in \mathbb{R}^m$, $d_M \in \mathbb{R}^n$ | $O(nm)$ | Với $m = \binom{k+2}{2}$: ACM ($k=3 \Rightarrow m=10$), DBLP ($k=4 \Rightarrow m=15$), Cora ($k=7 \Rightarrow m=36$), Wiki ($k=17 \Rightarrow m=171$). Không dựng $M = QQ^\top \in \mathbb{R}^{n \times n}$. |
| Spectral embedding & K-Means | $Z \in \mathbb{R}^{n \times k}$, tâm cụm $k \times k$, nhãn $n$ | $O(nk + k^2)$ | Economy SVD của $\hat Q$ tốn thêm $O(m^2)$ rất nhỏ. |
| **Tổng cộng** | — | **$O(\lvert E \rvert + n(d + m + k))$** | Khi bỏ $\lvert E \rvert$ khớp Table 1: $O(n(k + d + m))$. |

**So sánh với tiền nhiệm (Table 1):**
- **LSR, EnSC, SSC-OMP**: $O(n^2)$ do phải lưu ma trận tự biểu diễn/affinity đầy đủ; không mở rộng được lên đồ thị vài trăm nghìn nút như OGBN-arXiv ($n = 169{,}343 \Rightarrow n^2 \approx 2.87 \times 10^{10}$ phần tử $\approx 230$ GB `float64`).
- **k-Means, SGC, S²GC, GCC**: $O(n(k + d))$ (cộng $O(\lvert E \rvert)$ cho đồ thị thưa).
- **SAGSC**: $O(n(k + d + m))$; khi $k \ll d$ và $m = O(k^2) \lesssim d$, bộ nhớ tiệm cận nhóm SGC/GCC nhưng vẫn giữ được cơ chế subspace clustering. Điểm yếu về bộ nhớ sẽ xuất hiện nếu $k$ rất lớn (khi $m \propto k^2$ vượt $d$).

---

## 4. Ghi chú đọc Table 2–5 và Figure 2, 4, 5 (`04-09`)

### Table 2 — Thống kê dữ liệu benchmark
| Dataset | Nodes ($n$) | Edges ($\lvert E \rvert$) | Features ($d$) | Classes ($k$) | Imbalance |
| --- | ---: | ---: | ---: | ---: | ---: |
| ACM | 3,025 | 16,153 | 1,870 | 3 | 1.1 |
| Wiki | 2,405 | 14,001 | 4,973 | 17 | 45.1 |
| DBLP | 4,057 | 2,502,276 | 334 | 4 | 1.6 |

*Lưu ý khi kiểm chứng nguồn dữ liệu*: Archive `data.zip` từ repo SAGSC khớp chính xác ACM và DBLP khi đếm số phần tử khác 0 ở tam giác trên (gồm đường chéo) của `W`; riêng **Wiki** khớp $n = 2{,}405, d = 4{,}973, k = 17$ nhưng đếm cùng cách cho **12,761** cạnh thay vì 14,001 trong Table 2 (cần ghi minh bạch trong manifest và báo cáo). Tập **Cora** ($n = 2{,}708, d = 1{,}433, k = 7$) là bộ dữ liệu mới nhóm bổ sung cho E4, không có trong Table 2.

### Table 3 — Hiệu năng phân cụm chính (ACM, DBLP, Wiki — đơn vị %)
- Các mô hình kết hợp cả $(A, X)$ (SGC, S²GC, GCC, SAGSC) nhìn chung vượt trội các mô hình chỉ dùng $X$ (k-Means, LSR, EnSC, SSC-OMP) hoặc chỉ dùng $A$ (SC), ngoại trừ DBLP nơi đồ thị rất dày nên SC ($A$) đạt 91.0% CA.
- SAGSC đứng đầu toàn bộ 9 ô (3 tập × 3 độ đo): ACM (93.3 / 75.1 / 80.9), DBLP (93.1 / 78.1 / 83.2), Wiki (56.0 / 53.5 / 34.1).
- **Khác biệt giao thức quan trọng cần nêu khi so sánh**: Paper chạy **grid search siêu tham số $p$ theo accuracy** (tr. 7563) trên 10 lần chạy; nhóm cố định $p$ ($p=2$ cho ACM/DBLP/Cora, $p=4$ cho Wiki) để không rò rỉ nhãn khi chọn siêu tham số.

### Table 5 — Thời gian thực thi (giây)
- Paper chạy trên **TensorFlow + GPU 12 GB + RAM 12 GB** và tối ưu các baseline để chạy trên GPU:
  - ACM: k-means `4.29±0.7`, SC `2.15±0.32`, SGC `0.56±0.13`, SAGSC `0.40±0.05`.
  - DBLP: k-means `6.05±0.7`, SC `18.54±1.30`, SGC `0.19±0.04`, SAGSC `0.18±0.05`.
  - Wiki: k-means `24.25±0.3`, SC `2.86±0.44`, SGC `1.68±0.14`, SAGSC `1.07±0.09`.
- **Giới hạn so sánh ở E2**: Nhóm chạy trên CPU bằng NumPy/SciPy/scikit-learn và dùng PROPACK SVD (`src/subspace.py`) thay vì randomized SVD trên GPU. Do đó **chỉ so sánh trực tiếp thứ tự tương đối (ranking/speedup ratio)** giữa 4 phương pháp trên cùng máy của nhóm, không khẳng định thời gian tuyệt đối phải trùng khớp Table 5.

### Figure 2, Figure 4, Figure 5
- **Figure 2**: So sánh trực quan kiến trúc SAGSC (tránh dựng $C$ và $M$) với subspace clustering truyền thống (Figure 1).
- **Figure 4**: Đường cong Clustering Accuracy và Davies–Bouldin index theo power $p \in \{1, 6, \dots, 96\}$ trên ACM, DBLP, PubMed; gợi ý heuristic chọn $p$ kiểu elbow không dùng nhãn (chọn ngay trước "khuỷu tay" đầu tiên của chỉ số Davies–Bouldin).
- **Figure 5**: Kiểm định hậu nghiệm Nemenyi (mức tin cậy 90%, trung bình thứ hạng trên 4 metric × 6 tập = 24 xếp hạng) cho thấy SAGSC đứng độc lập ở nhóm hạng cao nhất.
