# Ba lựa chọn ablation study cho SAGSC

## Material Passport

- Origin Skill: academic-research-suite / experiment-agent.
- Origin Mode: plan.
- Origin Date: 2026-11-08.
- Verification Status: UNVERIFIED — chưa chạy thực nghiệm; các giả thuyết chưa được kiểm chứng.
- Version Label: ablation_research_v2.
- Phụ trách chính: Duy; Khang kiểm tra chéo và hỗ trợ graph/model cho AB3. Ba lựa chọn đã được đưa vào phạm vi E3 của kế hoạch cập nhật theo yêu cầu người dùng ngày 08/11/2026. Xác nhận của cả nhóm được theo dõi tại [registration.md](registration.md); chưa có kết quả thực nghiệm.

## 1. Mục tiêu và căn cứ

Đề bài yêu cầu ít nhất một ablation tự thiết kế, chưa có trong bài báo gốc, để kiểm chứng tầm quan trọng của một thành phần kỹ thuật. Tài liệu này ghi lại ba lựa chọn đã thảo luận:

| Mã | Lựa chọn | Thành phần được thay đổi | Loại thực nghiệm |
| --- | --- | --- | --- |
| AB1 | Bỏ bias trong quadratic kernel | Đặt bias từ $1/\sqrt{2}$ về $0$ | Component removal |
| AB2 | Bỏ chuẩn hóa degree của affinity | Không nhân kernel feature map với degree normalization | Component removal |
| AB3 | Thay chuẩn hóa đồ thị | Symmetric normalization → random-walk normalization | Component replacement |

E3 trong kế hoạch cập nhật gồm cả AB1, AB2 và AB3. Mỗi ablation có notebook riêng: `03_kernel_ablation.py`, `05_affinity_normalization_ablation.py`, `06_graph_normalization_ablation.py`. Mỗi biến thể phải so riêng với SAGSC đầy đủ, không đồng thời thay nhiều thành phần trong phép đối chiếu chính.

Nguồn đối chiếu:

- [Đề bài, mục nội dung thực nghiệm bắt buộc](../clustering-paper.md).
- [Kế hoạch nhóm, phạm vi E1–E4 và giao thức dùng chung](../clustering_plan.md).
- [PDF SAGSC](../../paper/paper.pdf): phương pháp ở trang 7561–7562, Algorithm 1 ở trang 7562, cấu hình kernel thực nghiệm ở trang 7563.
- [Thông tin xuất bản chính thức của SAGSC](https://ojs.aaai.org/index.php/AAAI/article/view/25918).

Trong bản PDF đang lưu, tác giả có trình bày kernel không bias và khả năng thêm bias, nhưng không thấy thực nghiệm đối chiếu riêng AB1–AB3. Tính mới ở đây là phép đối chiếu thực nghiệm so với paper, không phải tuyên bố các ý tưởng này chưa từng xuất hiện trong nghiên cứu khác.

## 2. Bản SAGSC đầy đủ và giao thức đối chiếu

### 2.1. Ký hiệu và pipeline

Quy ước mỗi node là một hàng. Với $n$ node, $d$ đặc trưng và $k$ cụm:

1. Chuẩn bị cùng adjacency không âm, đối xứng $A$ và đặc trưng $X \in \mathbb{R}^{n\times d}$. Giữ cố định cách xử lý self-loop để có $\widehat{A}$; chỉ dùng $\widehat{A}=A+I_n$ khi adjacency đầu vào chưa có self-loop theo quy ước dữ liệu.
2. Tính $D_A=\operatorname{diag}(\widehat{A}\mathbf{1}_n)$ và $S_{\mathrm{sym}}=D_A^{-1/2}\widehat{A}D_A^{-1/2}$.
3. Graph smoothing: $H=S_{\mathrm{sym}}^pX$.
4. Lấy $k$ vector kỳ dị trái đầu tiên của $H$ để tạo $U\in\mathbb{R}^{n\times k}$.
5. Ánh xạ kernel theo hàng: $Q=\Phi_b(U)\in\mathbb{R}^{n\times m}$, với $b=1/\sqrt{2}$ và $QQ^\top$ biểu diễn affinity $M$, trong đó $M_{ij}=(u_i^\top u_j+b)^2$.
6. Tính degree affinity ngầm: $\mathbf{d}_M=Q(Q^\top\mathbf{1}_n)$, $D_M=\operatorname{diag}(\mathbf{d}_M)$; chuẩn hóa $\widehat{Q}=D_M^{-1/2}Q$.
7. Lấy các vector kỳ dị trái thứ $2,\ldots,k+1$ của $\widehat{Q}$ để tạo embedding $Z\in\mathbb{R}^{n\times k}$ theo quy ước paper.
8. Chạy K-Means trên các hàng của $Z$, với `n_clusters=k` và `n_init=20`.

$D_A$ là degree của đồ thị đầu vào; $D_M$ là degree của affinity tạo từ kernel. Không dùng hai ma trận này thay thế nhau. Với quy ước $Q$ có shape $n\times m$, chuẩn hóa degree phải nhân bên trái; một số ký hiệu trong PDF cần diễn giải theo kích thước này. Không dựng $M$ kích thước $n\times n$ trong các run chính thức. Ký hiệu $\mathbf{1}_n$ là vector gồm $n$ phần tử bằng $1$; $u_i$ là vector cột tương ứng với hàng thứ $i$ của $U$.

### 2.2. Các điều kiện giữ cố định

| Nội dung | Quy ước |
| --- | --- |
| Dataset | ACM và Wiki, cùng phiên bản/checksum với E1 |
| Propagation order | ACM: $p=2$; Wiki: $p=4$, theo kế hoạch nhóm |
| Số cụm | Cùng $k$ với E1, bằng số lớp benchmark; công khai giả định biết trước $k$ |
| Seed | $0,1,\ldots,9$; cùng seed cho cặp Full/biến thể |
| Preprocessing | Cùng đặc trưng, adjacency, thứ tự node, self-loop và dtype |
| SVD/K-Means | Cùng solver, tolerance, cấu hình SVD, quy tắc chọn vector, cấu hình K-Means và cách truyền seed |
| Metric | ACC, NMI, ARI; báo cáo trung bình ± độ lệch chuẩn trên 10 seed |
| Sử dụng nhãn | Chỉ dùng cho đánh giá; không dùng để chọn cấu hình tốt nhất sau khi xem kết quả |
| Tracking | Lưu cấu hình, commit, phiên bản thư viện, seed, metric, runtime, trạng thái run và W&B ID; tách pilot/final |

Không tự thêm chuẩn hóa hàng $Z$, đổi quy tắc bỏ vector kỳ dị đầu tiên hoặc thay các bước khác ở riêng một biến thể. Mọi sai khác của bản tự cài đặt so với đặc tả phải được ghi trước khi chạy final.

Nếu degree bằng 0, xuất hiện NaN/Inf hoặc SVD không đủ chiều, phải lưu lỗi và kiểm tra nguyên nhân. Không âm thầm bỏ node, bỏ seed hoặc thêm epsilon riêng cho một biến thể. Nếu cần quy tắc xử lý số học, phải ghi trước và áp dụng nhất quán ở các cấu hình liên quan.

## 3. AB1 — Bỏ bias trong quadratic kernel

### Câu hỏi nghiên cứu

Bias trong quadratic kernel đóng góp thế nào vào chất lượng phân cụm của SAGSC trên ACM và Wiki?

### Giả thuyết

Giả thuyết nghiên cứu: bản có bias đạt chất lượng tốt hơn hoặc ổn định hơn bản không bias. Đây là kỳ vọng cần kiểm chứng, không phải kết luận có sẵn.

Với $a=u_i^\top u_j$, ta có:

$$
(a+b)^2=a^2+2ba+b^2.
$$

Bỏ bias loại cả thành phần tuyến tính và hằng số trong biểu thức affinity, nên có thể thay đổi cấu trúc tương đồng và degree affinity.

### Cách thực hiện

1. Dùng cùng $H$ và $U$ cho mỗi cặp dataset/seed.
2. Full SAGSC: $M_{ij}=(u_i^\top u_j+1/\sqrt{2})^2$.
3. SAGSC-NoBias: $M_{ij}=(u_i^\top u_j)^2$.
4. Xây dựng feature map đúng cho từng kernel. Không chỉ sửa giá trị bias trong metadata; trên ví dụ nhỏ cần kiểm tra $QQ^\top$ khớp kernel tính trực tiếp.
5. Tính lại $D_M$ từ affinity của từng phiên bản, rồi giữ nguyên bước chuẩn hóa, spectral embedding và K-Means. Degree thay đổi là hệ quả của việc đổi kernel, không phải một ablation thứ hai.
6. Chạy 10 seed/dataset/cấu hình, lưu ba metric và chênh lệch theo cùng seed.

### Cách trả lời từ kết quả

So sánh Full với NoBias trên từng dataset và từng metric theo quy tắc ở mục 6.

- Nếu Full tốt hơn nhất quán: có bằng chứng bias đóng góp tích cực trong phạm vi đã thử.
- Nếu chênh lệch nhỏ và không nhất quán qua seed: chưa có bằng chứng rõ rằng bias mang lại lợi ích đáng kể về mặt thực tiễn trong cấu hình này.
- Nếu NoBias tốt hơn: bias mặc định không có lợi trên dataset/cấu hình đó.
- Nếu kết quả khác nhau giữa ACM và Wiki: tác động của bias phụ thuộc dữ liệu; không kết luận bias luôn cần thiết hoặc luôn dư thừa.

Không kết luận nguyên nhân cơ chế chỉ từ metric. Muốn giải thích bằng phân bố affinity hoặc degree, cần đo và trình bày thêm các thống kê tương ứng.

## 4. AB2 — Bỏ chuẩn hóa degree của affinity

### Câu hỏi nghiên cứu

Chuẩn hóa theo degree của affinity trước spectral SVD có đóng góp vào chất lượng phân cụm của SAGSC không?

### Giả thuyết

Giả thuyết nghiên cứu: chuẩn hóa degree giúp giảm sự chi phối của các node có tổng trọng số affinity lớn, từ đó tạo embedding phù hợp hơn cho clustering. Hiệu quả có thể phụ thuộc độ không đồng đều của degree affinity.

Degree ở đây thuộc $M=QQ^\top$, không phải số cạnh của node trong đồ thị gốc. Giả thuyết không mặc định mọi node degree cao đều gây hại.

### Cách thực hiện

1. Dùng cùng $H$, $U$, bias $b=1/\sqrt{2}$ và $Q$ cho mỗi cặp dataset/seed.
2. Full SAGSC: chạy spectral SVD trên $\widehat{Q}=D_M^{-1/2}Q$.
3. SAGSC-NoAffinityNorm: chạy spectral SVD trực tiếp trên $Q$, tương đương thay nhân tử chuẩn hóa bằng ma trận đơn vị.
4. Cả hai giữ cùng quy tắc lấy vector thứ $2,\ldots,k+1$ và cùng bước K-Means. Không thay thêm chuẩn hóa hàng embedding.
5. Chạy 10 seed/dataset/cấu hình, lưu ACC/NMI/ARI và chênh lệch theo seed. Có thể lưu min/median/max của $\mathbf{d}_M$ để hỗ trợ diễn giải giả thuyết về degree.

Tên khuyến nghị trong báo cáo: **Affinity Degree Normalization Ablation**. Tránh gọi chung là “bỏ spectral normalization” vì dễ nhầm với chuẩn hóa hàng của embedding.

### Cách trả lời từ kết quả

- Nếu Full tốt hơn nhất quán: có bằng chứng bước chuẩn hóa affinity hữu ích trong pipeline đã cố định.
- Nếu hai bản tương đương về thực tiễn: lợi ích của chuẩn hóa chưa rõ trên các cấu hình đã thử.
- Nếu bản bỏ chuẩn hóa tốt hơn: bước này không giúp chất lượng trên dataset/cấu hình đó; vẫn phải báo cáo trung thực.
- Chỉ liên hệ mức cải thiện với độ lệch degree khi đã có số đo degree hỗ trợ, không suy diễn chỉ từ ACC/NMI/ARI.

Giới hạn: sau khi bỏ chuẩn hóa, vector kỳ dị đầu không còn mang cùng ý nghĩa như ở bản normalized. Giữ nguyên quy tắc bỏ vector đầu giúp giới hạn thay đổi ở một bước, nhưng kết luận chỉ dành cho phép loại bỏ đó trong pipeline SAGSC. Không gọi biến thể này là một triển khai chuẩn của mọi thuật toán unnormalized spectral clustering.

## 5. AB3 — Thay chuẩn hóa đồ thị

### Câu hỏi nghiên cứu

Thay symmetric normalization bằng random-walk normalization trong graph smoothing ảnh hưởng thế nào đến chất lượng SAGSC?

### Giả thuyết

Giả thuyết nghiên cứu: cơ chế trọng số dựa trên degree làm thay đổi biểu diễn sau propagation và kết quả phân cụm, đặc biệt khi degree đồ thị không đồng đều. Chưa đặt giả định rằng một kiểu chuẩn hóa luôn tốt hơn kiểu còn lại.

Symmetric normalization chia trọng số cạnh theo degree của cả hai đầu. Random-walk normalization chuẩn hóa mỗi hàng theo degree của node nhận thông tin trong phép nhân $SX$.

### Cách thực hiện

1. Dùng cùng $\widehat{A}$, $D_A$ và $X$; giữ nguyên quy tắc self-loop.
2. Full SAGSC: $S_{\mathrm{sym}}=D_A^{-1/2}\widehat{A}D_A^{-1/2}$, sau đó $H_{\mathrm{sym}}=S_{\mathrm{sym}}^pX$.
3. SAGSC-RW: $S_{\mathrm{rw}}=D_A^{-1}\widehat{A}$, sau đó $H_{\mathrm{rw}}=S_{\mathrm{rw}}^pX$.
4. Giữ $p=2$ cho ACM và $p=4$ cho Wiki ở cả hai phiên bản. Không tìm $p$ tối ưu riêng cho từng phiên bản trong phép đối chiếu chính.
5. Tính lại $U$ từ $H$ của từng phiên bản. Giữ nguyên rank $k$, quadratic kernel có bias, chuẩn hóa affinity, spectral embedding và cấu hình K-Means.
6. Chạy 10 seed/dataset/cấu hình. Nếu lưu degree đồ thị để phân tích, dùng $D_A$, không nhầm với $D_M$ của AB2.

Đồ thị có thể vẫn vô hướng và $\widehat{A}$ đối xứng dù toán tử $S_{\mathrm{rw}}$ không đối xứng. Điều này không ngăn bước SVD trên $H$; không được tự đối xứng hóa lại $S_{\mathrm{rw}}$, vì như vậy sẽ đổi thiết kế.

### Cách trả lời từ kết quả

- Nếu Full tốt hơn: symmetric normalization phù hợp hơn random-walk trong điều kiện đã thử.
- Nếu SAGSC-RW tốt hơn: có bằng chứng thay toán tử propagation có lợi ở cấu hình đó.
- Nếu chênh lệch nhỏ: chất lượng tương đối ít nhạy với hai cách chuẩn hóa trên các dataset/cấu hình đã thử; chưa chứng minh hai toán tử tương đương nói chung.
- Nếu tác động khác nhau giữa hai dataset: báo cáo sự phụ thuộc dữ liệu; chỉ giải thích bằng phân bố degree khi có thống kê hỗ trợ.

Hai phiên bản đều dùng graph structure. Do đó thực nghiệm này không trả lời câu hỏi “đồ thị có cần thiết không”, và cũng không chứng minh kiểu chuẩn hóa thắng là tối ưu trên mọi dataset hoặc mọi $p$.

## 6. Quy tắc phân tích và cách viết câu trả lời chung

Với mỗi dataset, metric $j$ và seed $s$, tính:

$$
\Delta_{s,j}
=\operatorname{score}^{\mathrm{Full}}_{s,j}
-\operatorname{score}^{\mathrm{Variant}}_{s,j}.
$$

Ở đây, $\operatorname{score}_{s,j}$ là giá trị metric $j$ tại seed $s$ của phiên bản tương ứng. ACC, NMI, ARI đều được đọc theo chiều càng cao càng tốt: $\Delta_{s,j}>0$ có lợi cho Full, $\Delta_{s,j}<0$ có lợi cho biến thể. Báo cáo metric trên thang $0$–$1$; khi trình bày chênh lệch bằng điểm phần trăm, dùng $100\Delta_{s,j}$ và ghi rõ đơn vị.

Đầu ra cho mỗi lựa chọn:

1. Bảng theo từng dataset: metric trung bình ± độ lệch chuẩn của Full và biến thể.
2. Bảng delta trung bình, độ lệch chuẩn của delta và số seed có delta dương/âm/bằng 0 cho từng metric. Không lấy hiệu hai độ lệch chuẩn làm độ lệch chuẩn của delta.
3. Hình cặp theo seed hoặc biểu đồ delta để thấy độ nhất quán, không chỉ trình bày seed tốt nhất.
4. Đoạn trả lời trực tiếp câu hỏi nghiên cứu, nêu dataset nào ủng hộ giả thuyết, dataset nào chưa ủng hộ và giới hạn kết luận.

Không gộp ba metric thành một điểm tùy ý. Nếu ACC, NMI, ARI cho kết quả khác chiều, trình bày sự khác biệt đó. Mười seed trên cùng một dataset mô tả biến động do các bước ngẫu nhiên, không phải mười dataset độc lập. Trung bình ± độ lệch chuẩn và đếm seed thắng chưa đủ để tuyên bố “có ý nghĩa thống kê”.

Nếu cần dùng từ “tương đương về thực tiễn”, nhóm phải đặt ngưỡng chênh lệch nhỏ nhất đáng quan tâm trước khi xem kết quả final, riêng cho từng metric. Nếu chưa có ngưỡng và phân tích phù hợp, chỉ mô tả mức chênh lệch quan sát được, không khẳng định tương đương.

Mẫu cách viết, chưa điền số thực nghiệm:

> Trên [dataset], bỏ/thay [thành phần] làm [metric] thay đổi [giá trị] so với bản đầy đủ. Chênh lệch cùng chiều ở [số seed]/10 seed; các metric còn lại [mô tả]. Kết quả [ủng hộ/chưa ủng hộ] giả thuyết trong phạm vi cấu hình đã thử. Chưa thể suy rộng kết luận sang dataset hoặc siêu tham số khác.

Runtime là thông tin phụ để mô tả đánh đổi; ba câu hỏi chính ở đây tập trung vào chất lượng. Nếu so runtime, dùng cùng giao thức E1/E2; không so thời gian một bản chạy đầy đủ với một bản được dùng sẵn $U$ hoặc $Q$ từ cache.

## 7. Khối lượng nếu thực hiện cả ba lựa chọn

| Cấu hình | ACM | Wiki | Tổng |
| --- | --- | --- | --- |
| Full SAGSC dùng chung | 10 seed | 10 seed | 20 run |
| AB1 — NoBias | 10 seed | 10 seed | 20 run |
| AB2 — NoAffinityNorm | 10 seed | 10 seed | 20 run |
| AB3 — RandomWalk | 10 seed | 10 seed | 20 run |
| Tổng | 40 | 40 | 80 run |

Nếu 20 run Full SAGSC của E1 khớp hoàn toàn cấu hình, dữ liệu và giao thức cần dùng, có thể tái sử dụng và cần chạy thêm 60 run. Giữ nguyên ID nguồn; cùng một run Full được dùng cho nhiều phép đối chiếu không trở thành các quan sát độc lập mới. Toàn dự án dự kiến có E1 120 + E3 thêm 60 + E4 40 = **220 run riêng biệt**; nếu phải chạy mới 20 đối chứng Full thì tăng lên **240 run**. Pilot, warm-up, clean run kiểm tra và code gốc đối chiếu tính riêng.

Theo [kế hoạch cập nhật](../clustering_plan.md), Duy chuẩn bị và chạy pilot cả ba ablation trước 20/11, hoàn thành run/phân tích trước 25/11 và khóa số liệu trước 27/11. Khang hỗ trợ graph/model, đối chứng Full và review; Trung phối hợp dữ liệu, metric, cấu hình và tracking. Thứ tự thực hiện AB1 → AB2 → AB3 giúp phát hiện lỗi theo từng thành phần, không phải lý do tự bỏ AB2/AB3. Nếu cần giảm phạm vi do nguồn lực, nhóm phải ghi quyết định và cập nhật đồng bộ kế hoạch, hồ sơ, checklist; không tự đánh dấu phần thiếu là hoàn thành.
