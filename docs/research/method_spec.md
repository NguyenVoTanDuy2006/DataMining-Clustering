# Đặc tả phương pháp SAGSC của nhóm

Phiên bản 0.1 · Ngày 2026-12-05 · Người soạn: Khang (TV1) · Task `05-01`, `05-03`, `05-04`, `05-05`

Nguồn công thức: [paper.pdf](../../paper/paper.pdf) (Fettal, Labiod, Nadif, AAAI 2023, tr. 7559–7567).

## 0. Cách đọc trạng thái

| Nhãn | Ý nghĩa |
| --- | --- |
| **Paper** | Paper nêu trực tiếp. |
| **Nhóm** | Lựa chọn của nhóm; paper không nêu hoặc nêu khác. |
| **Đã chốt (K)** | Phần của Khang đã cài đặt và có test. Chưa phải đồng thuận cả nhóm. |
| **Đề xuất (K)** | Khang phụ trách, chưa cài đặt và chưa xác nhận. |
| **Khang duyệt** | Khang đã xác nhận đề xuất; chưa cài đặt hoặc còn chờ người liên quan. |
| **Chờ D** / **Chờ T** | Đề xuất của Khang cho phần Duy hoặc Trung phụ trách, chưa được người đó xác nhận. |

Tài liệu này là bản đề xuất đầy đủ. Các task `05-0x` chỉ Done khi người liên quan xác nhận ở [mục 9](#9-xác-nhận).

## 1. Ký hiệu và shape

| Ký hiệu | Shape | Ý nghĩa |
| --- | --- | --- |
| $n$, $d$, $k$ | vô hướng | số node, số đặc trưng, số cụm |
| $p$ | vô hướng | số lượt lan truyền |
| $b$ | vô hướng | bias của quadratic kernel |
| $m$ | vô hướng | số chiều feature map, $m=\binom{k+2}{2}$ |
| $A$ | $n\times n$ | adjacency đối xứng, không âm |
| $X$ | $n\times d$ | đặc trưng node, mỗi hàng một node |
| $\hat A = A+I$ | $n\times n$ | adjacency có self-loop |
| $D_A=\mathrm{diag}(\hat A\mathbf 1)$ | $n\times n$ | degree **của đồ thị đầu vào** |
| $S$ | $n\times n$ | toán tử lan truyền |
| $H=S^pX$ | $n\times d$ | đặc trưng đã lan truyền |
| $U$ | $n\times k$ | $U^\top U=I_k$ |
| $C=UU^\top$ | $n\times n$ | ma trận hệ số, **không dựng** |
| $Q=\Phi_b(U)$ | $n\times m$ | feature map theo hàng |
| $M=QQ^\top$ | $n\times n$ | affinity, **không dựng** |
| $D_M=\mathrm{diag}(M\mathbf 1)$ | $n\times n$ | degree **của affinity**, lưu dạng vector |
| $\hat Q=D_M^{-1/2}Q$ | $n\times m$ | feature map đã chuẩn hóa |
| $Z$ | $n\times k$ | spectral embedding |

## 2. Bài toán và hàm mục tiêu

**Đầu vào** $A$, $X$, $k$. **Đầu ra** nhãn cụm $\pi\in\{0,\dots,k-1\}^n$. Nhãn thật chỉ dùng để đánh giá. Số cụm $k$ được giả định biết trước.

**Paper.** Tự biểu diễn tổng quát (Eq. (2)) là $\min_{C}\lVert X-CX\rVert^2+\Omega(C)$. SAGSC thay $X$ bằng $H=S^pX$ (Eq. (4)) rồi ràng buộc $C=UU^\top$ (Eq. (5)):

$$\min_{U}\ \lVert H-UU^\top H\rVert^2\quad\text{với}\quad U^\top U=I_k .$$

**Nhóm.** Paper không ghi chỉ số của chuẩn; nhóm hiểu là chuẩn Frobenius.

## 3. Pipeline

```mermaid
flowchart LR
    A["A: n×n"] --> G["graph<br/>S = chuẩn hóa(A+I)<br/>H = S^p X"]
    X["X: n×d"] --> G
    G -->|"H: n×d"| S["subspace<br/>k left singular vectors"]
    S -->|"U: n×k"| K["kernel<br/>Q = Φ_b(U)<br/>d_M = Q(Qᵀ1)"]
    K -->|"Q: n×m, d_M: n"| P["spectral<br/>SVD của D_M^-1/2 Q<br/>vector 2..k+1"]
    P -->|"Z: n×k"| C["K-Means"]
    C --> L["nhãn: n"]
```

### Pseudo-code (Full SAGSC)

```text
Vào: A, X, k, p, b = 1/√2, seed
1  Â ← A + I ;  D_A ← diag(Â·1)
2  S ← D_A^-1/2 · Â · D_A^-1/2
3  H ← X ; lặp p lần: H ← S·H
4  U ← k left singular vectors dẫn đầu của H
5  Q ← Φ_b(U)
6  d ← Q·(Qᵀ·1) ; nếu có d_i âm vượt ngưỡng DL-11: báo lỗi
7  Q̂ ← diag(s)·Q ; s_i = 1/√d_i nếu d_i vượt ngưỡng, còn lại s_i = 0
8  Z ← left singular vectors thứ 2..k+1 của Q̂
9  π ← K-Means(Z, k)
Ra: π, Z
```

Dòng 2–8 ứng với Algorithm 1; dòng 6 gộp các bước tính $r=Q^\top\mathbf 1$ và $D=\mathrm{diag}(Qr)$. Implementation kiểm tra ngưỡng degree ở DL-11 trước khi chia. Bước spectral yêu cầu hạng số của đầu vào ít nhất $k+1$, dùng ngưỡng $\max(n,m)\varepsilon\sigma_{\max}$ để tránh lấy vector từ không gian ứng với singular value bằng 0.

## 4. Từng module

| Module | Làm gì | Tại sao | Cách hoạt động |
| --- | --- | --- | --- |
| graph | Trộn đặc trưng của node với lân cận | Node cùng cụm có xu hướng liên kết; làm trơn giúp chúng gần nhau hơn trước bước tự biểu diễn | Nhân lặp toán tử thưa $S$ với $H$ |
| subspace | Tìm không gian con $k$ chiều tái tạo $H$ tốt nhất | Thay ma trận hệ số $n\times n$ bằng nhân tử $n\times k$ | Truncated SVD của $H$ |
| kernel | Biến $C$ có thể âm thành affinity không âm | Spectral clustering cần affinity đối xứng, không âm | Feature map bậc hai trên từng hàng của $U$ |
| spectral | Tạo embedding phổ của $M$ mà không dựng $M$ | Tránh bộ nhớ $O(n^2)$ | SVD của $\hat Q$, bỏ vector đầu |
| K-Means | Gán mỗi node vào một cụm | Rời rạc hóa embedding | K-Means trên các hàng của $Z$ |

## 5. Tính chất lý thuyết

Paper không phát biểu định lý hay bổ đề có chứng minh. Các tính chất dưới đây là phần paper nêu hoặc hệ quả toán học nhóm suy ra; cột cuối là test đối chứng.

| # | Tính chất | Nguồn | Giải thích | Test |
| --- | --- | --- | --- | --- |
| P1 | Nghiệm Eq. (5) là $k$ left singular vectors dẫn đầu của $H$; sai số bằng $\sqrt{\sum_{i>k}\sigma_i^2}$ | Paper nêu cách giải bằng SVD; định lý Eckart–Young cho tính tối ưu | $UU^\top H$ là phép chiếu trực giao hạng $k$ | `test_subspace.py` |
| P2 | $C=UU^\top$ đối xứng nhưng có thể có phần tử âm | Paper, Figure 3 | Là ma trận chiếu | `test_affinity_is_nonnegative_psd_...` |
| P3 | $M=C^{\circ2}$ hay $(C+b)^{\circ2}$ đối xứng, không âm, nửa xác định dương | Paper, Eq. (6)–(7) | $M=QQ^\top$ | như trên |
| P4 | $M\mathbf 1=Q(Q^\top\mathbf 1)$ | Paper, Algorithm 1 dòng 4–5 | Tính kết hợp của phép nhân | `test_implicit_degree_equals_row_sums` |
| P5 | Singular value lớn nhất của $\hat Q$ bằng 1, ứng với vector tỉ lệ $D_M^{1/2}\mathbf 1$ | Nhóm suy ra | $\hat Q\hat Q^\top=D_M^{-1/2}MD_M^{-1/2}$ | `test_left_normalization_of_q` |
| P6 | Khi $b=0$: $d_i=\lVert u_i\rVert^2$ | Nhóm suy ra | $\sum_j(u_i^\top u_j)^2=u_i^\top(U^\top U)u_i$ | `test_degree_without_bias_...` |
| P7 | Khi $b>0$: $d_i\ge b^2>0$ | Nhóm suy ra | $d_i\ge m_{ii}=(\lVert u_i\rVert^2+b)^2$ | `test_degree_with_bias_...` |
| P8 | $M$ không đổi khi thay $U$ bằng $UR$ với $R$ trực giao | Nhóm suy ra | $M$ chỉ phụ thuộc $C=UU^\top$ | `test_affinity_does_not_depend_on_basis_of_u` |

P5 giải thích vì sao bỏ vector đầu: nó chỉ phản ánh degree. Nếu đồ thị affinity không liên thông (chỉ có thể khi $b=0$), giá trị 1 bị lặp và vector bị bỏ không duy nhất.

P8 cho thấy dấu hoặc phép quay của $U$ không đổi affinity. Điều này không còn đúng nếu giá trị $\sigma_k$ và $\sigma_{k+1}$ của $H$ trùng nhau, vì khi đó không gian con cũng không duy nhất.

## 6. Interface giữa các module

Module đặt thẳng trong `src/`. Quy ước chung: hàng thứ $i$ của mọi ma trận ứng với node $i$; dữ liệu số là `float64`; nhãn là mảng nguyên; hàm không sửa đầu vào; `ValueError` cho đầu vào sai, `RuntimeError` khi tính toán không cho kết quả dùng được.

| Module | Chữ ký | Vào → ra | Seed | Phụ trách | Trạng thái |
| --- | --- | --- | --- | --- | --- |
| `data` | `load_dataset(name, *, root)` | → `DatasetBundle(name, adjacency, features, labels, n_clusters, checksum, metadata)` với `adjacency` CSR đối xứng $n\times n$ `float64`, `features` ndarray dense $n\times d$ `float64` | không | T | Trung xác nhận 2026-12-07 |
| `graph` | `propagate_features(adjacency, features, *, p, normalization="symmetric")` | $A,X\to H$ | không | K | Đã chốt (K) |
| `subspace` | `fit_subspace(propagated_features, *, k, seed=0)` | $H\to U$ | có | K | Đã chốt (K) |
| `kernel` | `feature_map(u, *, bias)` và `affinity_degree(q)` | $U\to Q$; $Q\to d$ | không | D | Chờ D |
| `spectral` | `spectral_embedding(q, *, k, normalize_affinity=True)` | $Q\to Z$ | không | D | Chờ D |
| `model` | `fit_predict(adjacency, features, config)` | → `labels` $n$, `embedding` $n\times k$ | trong `config` | K | Khang duyệt 2026-12-05 |
| `baselines` | `kmeans_features(features, *, k, seed, n_init=20)`; `spectral_graph(adjacency, *, k, seed)`; `sgc_kmeans(adjacency, features, *, p, k, seed, n_init=20)` | → `labels` $n$ | có | T, D | Trung xác nhận 2026-12-07 (`kmeans_features`, `sgc_kmeans`); chờ D (`spectral_graph`) |
| `metrics` | `evaluate(y_true, y_pred)` | → `{"acc","nmi","ari"}`, thang 0–1 | không | T | Trung xác nhận 2026-12-07 |
| `tracking` | `save_run(record, *, out_dir)` | `dict` → đường dẫn file raw JSON (và tổng hợp CSV) | không | T | Trung xác nhận 2026-12-07 |

Chi tiết lỗi của `graph` và `subspace`: [hợp đồng Python](../specs/001-graph-propagation-svd/contracts/python-api.md).

`config` của `model` gồm: `k`, `p`, `bias`, `graph_normalization`, `normalize_affinity`, `seed`, `n_init`. Giá trị mặc định là cấu hình Full; `k` và `p` bắt buộc truyền.

Trường của `record` cho `tracking` (task `08-10`, Trung xác nhận 2026-12-07): `run_key`, `timestamp_utc`, `dataset`, `checksum`, `method`, `variant`, `seed`, `p`, `k`, `b`, `graph_normalization`, `normalize_affinity`, `solver`, `n_init`, `stage`, `status`, `error_message`, `commit`, `environment` (gồm `hardware`, `blas_threads`, phiên bản Python/thư viện), `acc`, `nmi`, `ari`, `runtime_s`, `wandb_id`, `source_id`.

## 7. Cấu hình thí nghiệm và ablation (`05-04`)

### Bốn cấu hình

| Cấu hình | `bias` | `normalize_affinity` | `graph_normalization` | Ablation |
| --- | --- | --- | --- | --- |
| Full | $1/\sqrt2$ | `True` | `symmetric` | đối chứng |
| NoBias | **0** | `True` | `symmetric` | AB1 |
| NoAffinityNorm | $1/\sqrt2$ | **False** | `symmetric` | AB2 |
| RandomWalk | $1/\sqrt2$ | `True` | **random_walk** | AB3 |

Mỗi biến thể chỉ đổi ô in đậm. Giữ cố định dataset và checksum, preprocessing, self-loop, $p$, $k$, seed, solver, quy tắc chọn vector và cấu hình K-Means. Đại lượng phụ thuộc thành phần đã đổi được tính lại. Phạm vi và cách phân tích theo [tài liệu ablation](ablation_study-research.md).

### Tham số

| Tham số | Giá trị | Nguồn | Trạng thái |
| --- | --- | --- | --- |
| $p$ | ACM 2, DBLP 2, Wiki 4, Cora 2 | Nhóm ([kế hoạch](../plan.md)); không chọn bằng nhãn | Khang, Trung duyệt; chờ D |
| $k$ | số lớp benchmark; Cora 7 | Nhóm | Khang, Trung duyệt; chờ D |
| $b$ | $1/\sqrt2$ | Paper, tr. 7563 | Paper |
| seed | 0–9, truyền vào mọi bước ngẫu nhiên | Nhóm | Khang, Trung duyệt; chờ D |
| K-Means | `n_clusters=k`, `n_init=20`, `init="k-means++"`, `max_iter=300`, `tol=1e-4`, `algorithm="lloyd"`, `random_state=seed` | Nhóm; paper chỉ yêu cầu một thuật toán phân cụm | Trung xác nhận 2026-12-07 |

Paper báo cáo kết quả sau grid search theo accuracy (tr. 7563). Nhóm cố định $p$, nên khi so với Table 3 phải nêu khác biệt này. SGC + K-Means dùng cùng $p$ với SAGSC là lựa chọn của nhóm.

### Thiếu hạng và lỗi số học

Khang duyệt ngày 2026-12-05; phần $\hat Q$ và degree affinity còn chờ Duy.

- $k$ lớn hơn hạng số của $H$: `fit_subspace` báo lỗi. Không tự giảm $k$.
- $Q$ không đủ $k+1$ hướng ($n<k+1$ hoặc hạng số của $\hat Q$ nhỏ hơn $k+1$): báo lỗi.
- Với $\tau_d=n\varepsilon\max_j d_j$, degree $d_i<-\tau_d$ là lỗi số học. Nếu $|d_i|\le\tau_d$, hệ số chuẩn hóa và hàng embedding tương ứng bằng 0. Hàng này vẫn được gán nhãn bởi K-Means.
- Run lỗi được lưu với `status` thất bại và nguyên nhân. Không thay seed để né lỗi.

## 8. Nhật ký quyết định kỹ thuật (`05-05`)

| ID | Vấn đề | Paper | Quyết định của nhóm | Lý do | Đối chứng | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- |
| DL-01 | Self-loop | Eq. (1): $\hat A=A+I$ | Luôn cộng $I$, kể cả khi đường chéo đã khác 0. Loader giữ nguyên trọng số và self-loop nguồn của ACM/DBLP/Wiki (chỉ `eliminate_zeros()`); riêng Cora lấy hợp vô hướng cạnh trích dẫn (không có self-loop gốc) | Khớp dữ liệu chuẩn SAGSC (Wiki có trọng số > 1 và self-loop sẵn) và đúng công thức $\hat A=A+I$ | `test_existing_self_loop_is_incremented` | Đã chốt (K, T) |
| DL-02 | Đối xứng của $A$ | $A$ đối xứng | Yêu cầu đối xứng tuyệt đối | Lỗi dữ liệu lộ ra sớm | `test_invalid_adjacency` | Đã chốt (K) |
| DL-03 | Lan truyền | $H=S^pX$ | Nhân lặp trên CSR; $X$ dense | Không tạo $S^p$ | `test_two_hops_match_reference_operator` | Đã chốt (K) |
| DL-04 | Solver của $U$ | Phân tích chi phí với randomized SVD | SVD của NumPy khi $\max(n,d)\le64$ hoặc $k=\min(n,d)$; còn lại PROPACK có seed | SciPy sẵn có, tái lập được. **Khác paper**, cần ghi khi so runtime | `test_partial_branch_matches_economy_svd` | Đã chốt (K) |
| DL-05 | Rank và tolerance | Không nêu | $\tau=\max(n,d)\,\varepsilon\,\sigma_{\max}$; nhánh partial kiểm tra thêm $U^\top H$ và $\lvert U^\top U-I\rvert\le10^{-8}$ | PROPACK có thể trả singular value giả khi thiếu hạng | `test_rank_one_partial_branch_is_rejected` | Đã chốt (K) |
| DL-06 | Hệ số feature map | Eq. (8) như in không có hệ số $\sqrt2$, $\sqrt{2b}$ | $\Phi_b(x)=[x_i^2,\ \sqrt2\,x_ix_j\ (i<j),\ \sqrt{2b}\,x_i,\ b]$; khi $b=0$ giữ các cột 0 để $m$ không đổi | Chỉ dạng này cho $QQ^\top=(UU^\top+b)^{\circ2}$ | `test_feature_map_reproduces_kernel`, `test_equation_8_as_printed_...` | Chờ D |
| DL-07 | Phía chuẩn hóa | Algorithm 1 dòng 6 viết $QD^{-1/2}$ | $\hat Q=D^{-1/2}Q$ | $D$ là $n\times n$, $Q$ là $n\times m$; Figure 3 dùng $D^{-1/2}$ bên trái | `test_left_normalization_of_q` | Chờ D |
| DL-08 | SVD của $\hat Q$ | Phân tích chi phí với truncated SVD | Economy SVD của NumPy ($O(nm^2)$) | $m$ nhỏ (10 khi $k=3$, 171 khi $k=17$); kết quả không phụ thuộc seed. **Khác paper** | thuộc `07-02` | Chờ D |
| DL-09 | Chọn vector | Thứ 2 đến $k+1$ | Giữ như paper, cả ở AB2 | P5; AB2 chỉ đổi bước chuẩn hóa | `test_left_normalization_of_q` | Chờ D |
| DL-10 | Chuẩn hóa L2 từng hàng $Z$ | Viện dẫn NJW (có bước này) nhưng Algorithm 1 không ghi | **Không** chuẩn hóa hàng | Theo Algorithm 1. Đây là điểm paper chưa rõ; không khẳng định tác giả làm vậy | đối chiếu ở `09-11` | Chờ D |
| DL-11 | Zero degree | Không nêu | $\tau_d=n\varepsilon\max_j d_j$. Với $d_i>\tau_d$, chia hàng của $Q$ cho $\sqrt{d_i}$. Với $|d_i|\le\tau_d$, giữ node với hàng embedding 0. Báo lỗi nếu $d_i<-\tau_d$ hoặc thiếu hạng. | Chuẩn hóa bằng giả nghịch đảo đường chéo giữ node cô lập, tránh khuếch đại nhiễu số học và dùng cùng quy tắc cho các cấu hình có chuẩn hóa. | `test_zero_degree_embedding_matches_supported_subgraph`, `test_no_bias_keeps_isolated_node_with_zero_affinity` | Đã triển khai, chờ chốt giao thức final |
| DL-12 | Dtype và dấu | Không nêu | `float64`; không cố định dấu singular vector; so sánh bằng không gian con hoặc metric | P8; K-Means bất biến với phép đổi dấu cột | `test_affinity_does_not_depend_on_basis_of_u` | Đã chốt (K) cho $U$; chờ D cho $Z$ |
| DL-13 | K-Means | Không nêu cấu hình | Như bảng tham số ở mục 7 | Tái lập giữa các cấu hình | `test_baselines.py` | Đã chốt (T) |
| DL-14 | Metrics | CA, NMI, ARI | ACC theo Hungarian; NMI `average_method="arithmetic"`; lưu thang 0–1, báo cáo dạng % | Thống nhất đơn vị | `test_metrics.py` | Đã chốt (T) |

## 9. Xác nhận

| Người | Phạm vi cần xác nhận | Ngày | Ghi chú |
| --- | --- | --- | --- |
| Khang | Giao diện `graph`, `subspace` (spec 001) | 2026-12-05 | Đã xác nhận |
| Khang | Interface `model`; xử lý thiếu hạng và zero degree; $p$ và seed | 2026-12-05 | Đã xác nhận |
| Khang | Mục 1–5, DL-01 đến DL-05 | | |
| Duy | `kernel`, `spectral`, DL-06 đến DL-12, `05-02` | | |
| Trung | `data`, `baselines`, `metrics`, `tracking`, tham số K-Means, DL-01 (data), DL-13, DL-14 | 2026-12-07 | Đã xác nhận (trả `DatasetBundle`, giữ self-loop/trọng số nguồn ACM/DBLP/Wiki, bổ sung `run_key`/`timestamp_utc`/`error_message`, `n_init=20`) |

Đối chiếu implementation cho DL-06 đến DL-12: [kernel](../../src/kernel.py), [spectral](../../src/spectral.py), [unit tests](../../tests/test_kernel_spectral.py) và [ví dụ tính tay](reading_Duy.md#affinity-và-spectral-embedding). Test so sánh $QQ^\top$ và degree với kernel tính trực tiếp, rồi so không gian con của embedding với eigendecomposition của affinity trên ma trận nhỏ cho cả hai bias và cả hai chế độ chuẩn hóa.
