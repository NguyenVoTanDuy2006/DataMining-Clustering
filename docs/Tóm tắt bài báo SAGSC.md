# Tóm tắt bài báo SAGSC – Scalable Attributed-Graph Subspace Clustering

Thông tin bài báo

| Thông tin    | Chi tiết                                                   |
| ------------ | ---------------------------------------------------------- |
| Tên          | Scalable Attributed-Graph Subspace Clustering (SAGSC)      |
| Tác giả      | Chakib Fettal, Lazhar Labiod, Mohamed Nadif                |
| Hội nghị     | AAAI 2023 – CORE A\*                                       |
| Ngày công bố | 26/06/2023                                                 |
| Lĩnh vực     | Graph Clustering, Subspace Clustering, Spectral Clustering |

[Paper gốc – PDF](https://ojs.aaai.org/index.php/AAAI/article/download/25918/25690?utm_source=chatgpt.com) · [Official GitHub](https://github.com/chakib401/SAGSC?utm_source=chatgpt.com)

## 1. Abstract – Tóm tắt nghiên cứu

Các phương pháp phân cụm đồ thị hiện đại, đặc biệt là Graph Convolutional Networks (GCN), đạt chất lượng cao nhưng thường có kiến trúc phức tạp và chi phí tính toán lớn.

Trong khi đó, Subspace Clustering có tiềm năng khai thác cấu trúc dữ liệu hiệu quả nhưng gặp vấn đề về khả năng mở rộng vì phải xử lý những ma trận có kích thước lớn.

SAGSC đề xuất một phương pháp phân cụm đồ thị hiệu quả hơn bằng cách kết hợp:

- Laplacian Smoothing để học biểu diễn node từ cả thuộc tính và cấu trúc đồ thị.
- Low-rank Subspace Clustering để giảm chi phí lưu trữ và tính toán.
- Implicit Spectral Clustering để tạo cụm mà không cần xây dựng ma trận affinity đầy đủ.

Kết quả thực nghiệm trên sáu bộ dữ liệu đồ thị cho thấy SAGSC đạt chất lượng phân cụm cạnh tranh hoặc tốt hơn các phương pháp đối chứng, đồng thời có thời gian thực thi thấp.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://ojs.aaai.org\&sz=32)

ojs.aaai.org



## 2. Problem Description – Mô tả bài toán

Bài toán: Attributed Graph Clustering (phân cụm các đỉnh của đồ thị có thuộc tính).

Ví dụ: Cho một mạng lưới các bài báo khoa học. Mỗi đỉnh là một bài báo, cạnh thể hiện quan hệ trích dẫn, và mỗi đỉnh chứa vector đặc trưng biểu diễn nội dung bài báo.

Mục tiêu là phân các bài báo thành những nhóm có chủ đề tương đồng, sử dụng đồng thời nội dung và quan hệ trích dẫn, không sử dụng nhãn chủ đề trong quá trình phân cụm.

### Input và quy ước ký hiệu

Đầu vào là đồ thị vô hướng có thuộc tính nút:

\[
G=(V,E,A,X),\qquad |V|=n,\qquad A\in\mathbb{R}^{n\times n},\qquad
X\in\mathbb{R}^{n\times d}.
\]

Mỗi hàng của \(X\) là vector đặc trưng của một nút; \(A_{ij}\) là trọng số cạnh nối nút \(i\) và \(j\). Với đồ thị không trọng số, \(A_{ij}\in\{0,1\}\). Bài toán cần chia các nút thành \(k\) cụm; \(p\) là số bước lan truyền trên đồ thị.

| Ký hiệu | Kích thước / miền | Ý nghĩa |
| --- | --- | --- |
| \(G=(V,E,A,X)\) | \(n\) nút | Đồ thị đầu vào cùng cấu trúc cạnh và thuộc tính nút |
| \(A\) | \(n\times n\) | Ma trận kề đối xứng của đồ thị |
| \(X\) | \(n\times d\) | Ma trận đặc trưng nút; \(d\) là số đặc trưng |
| \(I_n\) | \(n\times n\) | Ma trận đơn vị |
| \(\widetilde A=A+I_n\) | \(n\times n\) | Ma trận kề sau khi thêm self-loop |
| \(\widetilde D\) | \(n\times n\), đường chéo | \(\widetilde D_{ii}=\sum_j\widetilde A_{ij}\), bậc nút sau khi thêm self-loop |
| \(S=\widetilde D^{-1/2}\widetilde A\widetilde D^{-1/2}\) | \(n\times n\) | Ma trận truyền đã chuẩn hóa đối xứng |
| \(p\) | Số nguyên không âm | Bậc truyền; \(S^p\) áp dụng phép truyền \(p\) lần |
| \(H=S^pX\) | \(n\times d\) | Biểu diễn nút sau truyền đặc trưng |
| \(k\) | Số nguyên dương | Số cụm yêu cầu và hạng của biểu diễn thấp |
| \(U\) | \(n\times k\) | Các vector kỳ dị trái được giữ từ \(H\), với \(U^\top U=I_k\) |
| \(C=UU^\top\) | \(n\times n\) | Ma trận tự biểu diễn hạng không quá \(k\); không cần dựng trực tiếp |
| \(\Phi\) | \(\mathbb R^k\to\mathbb R^m\) | Ánh xạ đặc trưng của kernel bậc hai, áp dụng cho từng hàng của \(U\) |
| \(Q=\Phi(U)\) | \(n\times m\) | Ma trận các vector sau ánh xạ kernel |
| \(M=QQ^\top\) | \(n\times n\) | Ma trận affinity đối xứng, không âm; không cần tạo tường minh |
| \(D\) | \(n\times n\), đường chéo | Ma trận bậc affinity: \(D_{ii}=\sum_jM_{ij}\) |
| \(Z\) | \(n\times k\) | Spectral embedding được đưa vào K-Means |
| \(\pi=\{\mathcal C_1,\ldots,\mathcal C_k\}\) | Phân hoạch của \(V\) | Kết quả, trong đó các cụm rời nhau và hợp của chúng bằng \(V\) |

Mỗi nút được gán vào đúng một cụm. Các ký hiệu \(\mathcal C_i\) dùng cho cụm để tránh nhầm với ma trận hệ số \(C\).

Lưu ý: SAGSC yêu cầu cung cấp số cụm \(k\) trước khi chạy, khác với FINCH ở chế độ phân cụm phân cấp không cần biết trước số cụm.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://ojs.aaai.org\&sz=32)

ojs.aaai.org



## 3. Research Gap – Khoảng trống nghiên cứu

Paper tập trung vào ba vấn đề.

| Research gap                                 | Hạn chế của phương pháp trước                                                                                                         |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| G1. Độ phức tạp của GCN                      | Nhiều phương pháp graph clustering sử dụng neural network phức tạp, cần tối ưu nhiều trọng số và tốn tài nguyên tính toán.            |
| G2. Khả năng mở rộng của Subspace Clustering | Các phương pháp self-expressive truyền thống cần ma trận hệ số \(C\in\mathbb{R}^{n\times n}\), khiến bộ nhớ tăng theo \(O(n^2)\). |
| G3. Chi phí của Spectral Clustering          | Việc xây dựng ma trận affinity lớn và thực hiện eigendecomposition làm tăng chi phí khi số node lớn.                                  |

Research Question chính:

> Làm thế nào để tận dụng ưu điểm của Subspace Clustering trong phân cụm đồ thị, nhưng tránh chi phí tính toán và bộ nhớ lớn, đồng thời duy trì chất lượng clustering cao?

Đây là khoảng trống nghiên cứu mà SAGSC hướng tới giải quyết.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://ojs.aaai.org\&sz=32)

ojs.aaai.org



## 4. Proposed Method – Phương pháp đề xuất

**Pipeline:** \((A,X)\longrightarrow S\longrightarrow H=S^pX\longrightarrow U\longrightarrow Q=\Phi(U)\longrightarrow Z\longrightarrow\pi\).

- Truyền đặc trưng trên đồ thị để thu được \(H\).
- Dùng các vector kỳ dị trái hàng đầu của \(H\) để tạo \(U\), rồi biểu diễn hệ số hạng thấp \(C=UU^\top\).
- Ánh xạ từng hàng của \(U\) qua \(\Phi\), thực hiện spectral clustering ngầm bằng SVD trên ma trận đã chuẩn hóa, rồi chạy K-Means trên \(Z\).
- Đầu ra \(\pi\) là phân hoạch các nút thành \(k\) cụm.

Sơ đồ tóm lược dựa trên Figure 3 và Algorithm 1 của paper, được trình bày lại.

### Giải thích từng giai đoạn

Stage 1 – Graph Representation Learning

Thêm self-loop rồi chuẩn hóa đối xứng ma trận kề:

\[
\widetilde A=A+I_n,\qquad
\widetilde D_{ii}=\sum_{j=1}^{n}\widetilde A_{ij},\qquad
S=\widetilde D^{-1/2}\widetilde A\widetilde D^{-1/2}.
\]

Truyền đặc trưng \(p\) bước:

\[
H=S^pX\in\mathbb{R}^{n\times d}.
\]

Mỗi bước tổng hợp thông tin từ các nút lân cận. Vì \(S\) đã bao gồm self-loop, nút cũng giữ một phần thông tin đặc trưng của chính nó.

Stage 2 – Efficient Subspace Clustering

SAGSC tìm ma trận \(U\) gồm \(k\) vector kỳ dị trái ứng với các giá trị kỳ dị lớn nhất của \(H\). Tương đương, \(U\) giải bài toán:

\[
\min_{U\in\mathbb{R}^{n\times k}}\left\|H-UU^\top H\right\|_F^2
\quad\text{với điều kiện}\quad U^\top U=I_k.
\]

Sau đó đặt \(C=UU^\top\in\mathbb{R}^{n\times n}\). Ma trận \(C\) có hạng không quá \(k\); thuật toán chỉ cần lưu \(U\), nên tránh lưu tường minh \(n^2\) phần tử của \(C\).

Ở đây \(\|\cdot\|_F\) là chuẩn Frobenius. Điều kiện trực giao giữ cho các cột của \(U\) trực chuẩn; nghiệm là không gian con sinh bởi \(k\) vector kỳ dị trái hàng đầu của \(H\).

Stage 3 – Implicit Spectral Clustering

Áp dụng ánh xạ đặc trưng kernel bậc hai \(\Phi\) theo từng hàng của \(U\):

\[
Q=\Phi(U)\in\mathbb{R}^{n\times m},\qquad
M=QQ^\top\in\mathbb{R}^{n\times n}.
\]

Trong thí nghiệm, kernel là \(K(u_i,u_j)=(u_i^\top u_j+c)^2\), với bias \(c=1/\sqrt{2}\). Do đó \(M_{ij}=K(u_i,u_j)\); ma trận affinity đối xứng và không âm. Với ánh xạ tường minh bậc hai có bias, \(m=\binom{k+2}{2}=(k+1)(k+2)/2\).

Gọi \(\mathbf 1_m\) là vector toàn số 1, đặt \(r=Q^\top\mathbf 1_n\) và \(D=\operatorname{diag}(Qr)\). Khi đó \(D_{ii}=\sum_jM_{ij}\) là tổng hàng thứ \(i\) của affinity. Chuẩn hóa embedding theo từng nút:

\[
\widehat Q=D^{-1/2}Q\in\mathbb{R}^{n\times m}.
\]

Lấy SVD \(\widehat Q=L\Sigma R^\top\). Ma trận \(Z\in\mathbb{R}^{n\times k}\) gồm các cột thứ \(2,\ldots,k+1\) của \(L\), tức bỏ vector kỳ dị đầu tiên theo quy ước NJW trong bài. Chạy K-Means trên các hàng của \(Z\) để thu được phân hoạch \(\pi\). Cách làm này không cần tạo trực tiếp \(M\).

### Độ phức tạp tính toán

Paper đưa ra độ phức tạp thời gian tổng quát:

\[ O\left(p|E|d+n(d+m)\log k+nk^2\right) \]

Trong đó \(|E|\) là số cạnh, \(d\) là số chiều đặc trưng và \(m\) là số chiều của kernel feature map. Với quadratic kernel có bias được sử dụng trong bài, \(m=\binom{k+2}{2}=(k+1)(k+2)/2\).

Ưu điểm là tránh những ma trận kích thước \(n\times n\) trong pipeline Subspace Clustering truyền thống, giúp phương pháp dễ mở rộng hơn với đồ thị lớn khi \(k\) tương đối nhỏ.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://ojs.aaai.org\&sz=32)

ojs.aaai.org



## 5. Evaluation – Cách đánh giá

### Datasets

Paper sử dụng sáu bộ dữ liệu thực tế:

| Dataset          | Số node | Số lớp |
| ---------------- | ------- | ------ |
| ACM              | 3.025   | 3      |
| DBLP             | 4.057   | 4      |
| Wiki             | 2.405   | 17     |
| Amazon Computers | 13.381  | 10     |
| PubMed           | 19.717  | 3      |
| OGBN-arXiv       | 169.343 | 40     |

Các phương pháp đối chứng bao gồm K-Means, Spectral Clustering, SGC, S²GC, GCC, GIC và một số thuật toán Subspace Clustering.

### Evaluation Metrics

Ba chỉ số chính được paper báo cáo:

| Metric                              | Ý nghĩa                                                                   | Mong muốn         |
| ----------------------------------- | ------------------------------------------------------------------------- | ----------------- |
| Clustering Accuracy (CA/ACC)        | Tỷ lệ node được gán đúng cụm sau khi ánh xạ nhãn cụm với nhãn thật        | Càng cao càng tốt |
| Normalized Mutual Information (NMI) | Đo lượng thông tin chung giữa nhãn cụm dự đoán và nhãn thật               | Càng cao càng tốt |
| Adjusted Rand Index (ARI)           | Đo mức độ tương đồng giữa hai phân hoạch, có điều chỉnh yếu tố ngẫu nhiên | Càng cao càng tốt |

Ngoài ra, tác giả còn đánh giá thời gian thực thi, ảnh hưởng của propagation order \(p\), và sử dụng kiểm định Nemenyi để so sánh các phương pháp.

Các thí nghiệm được chạy 10 lần, báo cáo trung bình và độ lệch chuẩn. Môi trường gốc gồm GPU 12 GB và RAM 12 GB.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://ojs.aaai.org\&sz=32)

ojs.aaai.org



## 6. Results – Kết quả đạt được

Các số liệu dưới đây được lấy từ Table 3 và Table 4 của bài báo, không phải kết quả tái hiện.

| Dataset          | ACC (%) | NMI (%) | ARI (%) |
| ---------------- | ------- | ------- | ------- |
| ACM              | 93,3    | 75,1    | 80,9    |
| DBLP             | 93,1    | 78,1    | 83,2    |
| Wiki             | 56,0    | 53,5    | 34,1    |
| Amazon Computers | 69,0    | 58,2    | 48,2    |
| PubMed           | 71,1    | 32,9    | 34,1    |
| OGBN-arXiv       | 47,8    | 47,1    | 38,4    |

Các phát hiện chính:

- SAGSC đứng đầu ở toàn bộ 9 phép so sánh metric trên ba dataset nhỏ ACM, DBLP và Wiki.
- Trên ba dataset lớn hơn, SAGSC đứng đầu 8/9 phép so sánh; riêng ARI trên Amazon Computers đứng thứ hai.
- Trên OGBN-arXiv, ACC đạt 47,8%, so với 41,9% của phương pháp đứng thứ hai (S²GC), tương đương cải thiện khoảng 14,1% tương đối.
- Về thời gian thực thi, SAGSC đạt 0,40 giây trên ACM, 0,18 giây trên DBLP và 35,64 giây trên OGBN-arXiv trong môi trường thực nghiệm của tác giả.

So sánh ACC trên OGBN-arXiv

So sánh Clustering Accuracy của SAGSC với các baseline trên OGBN-arXiv, theo Table 4.

0%15%30%45%60%SGCGICS²GCGCCSAGSC

ACC càng cao càng tốt. Các số liệu được trích từ Table 4.

Nhìn chung, kết quả hỗ trợ nhận định rằng mô hình có thể kết hợp hiệu quả chất lượng phân cụm và khả năng mở rộng. Tuy nhiên, không nên hiểu rằng SAGSC luôn đứng đầu mọi metric trên mọi loại dữ liệu.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://ojs.aaai.org\&sz=32)

ojs.aaai.org



## 7. Limitations – Hạn chế

Cần phân biệt hạn chế được tác giả trực tiếp thảo luận và những hạn chế có thể suy ra để phản biện.

### A. Hạn chế được paper thừa nhận

L1. Nhạy cảm với propagation order \(p\)

Đây là hạn chế rõ nhất mà tác giả thảo luận.

- Nếu \(p\) quá nhỏ: node chưa tiếp nhận đủ thông tin từ lân cận.
- Nếu \(p\) quá lớn: xảy ra hiện tượng over-smoothing, làm biểu diễn của các node trở nên quá giống nhau.
- Paper sử dụng tìm kiếm tham số và đề xuất heuristic dựa vào elbow trên đồ thị chỉ số Davies–Bouldin, nhưng việc chọn tham số tối ưu vẫn là một vấn đề.

Figure 4 cho thấy độ chính xác thay đổi theo giá trị \(p\).&#x20;

[image](https://www.google.com/s2/favicons?domain=https://ojs.aaai.org\&sz=32)

ojs.aaai.org



### B. Hạn chế có thể suy ra từ thiết kế và thực nghiệm

Những nội dung sau là phân tích của mình dựa trên phương pháp trong paper, chưa phải các nhược điểm đều được tác giả chứng minh thực nghiệm.

| Limitation                                              | Giải thích                                                                                                                                                                                |
| ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| L2. Phải biết trước số cụm \(k\)                      | Thuật toán cần \(k\) để xây dựng biểu diễn và tạo phân hoạch. Trong dữ liệu thực tế, số cộng đồng thường không biết trước.                                                              |
| L3. Phụ thuộc vào cấu trúc đồ thị                       | Laplacian Smoothing dựa vào quan hệ láng giềng. Nếu các node kết nối nhiều với những node khác lớp (heterophily), smoothing có thể trộn lẫn đặc trưng giữa các cụm.                       |
| L4. Chưa đánh giá đầy đủ tính chống chịu với nhiễu      | Paper không có thực nghiệm riêng biệt có hệ thống về missing edges, noisy features hoặc graph perturbation.                                                                               |
| L5. Việc chọn tham số trong benchmark sử dụng nhãn thật | Tác giả dùng grid search theo clustering accuracy để báo cáo kết quả tốt nhất. Trong một ứng dụng hoàn toàn không giám sát, nhãn thật thường không tồn tại để chọn tham số theo cách này. |
| L6. Chi phí còn phụ thuộc vào số cụm                    | Với quadratic kernel, số chiều ánh xạ tăng theo \(O(k^2)\). Vì vậy hiệu quả trên dữ liệu có số cụm rất lớn vẫn cần kiểm chứng thêm.                                                     |

### Gợi ý 2 hạn chế tốt nhất để nhóm khai thác

Với yêu cầu Critical Analysis của đồ án HCMUS, mình khuyên chọn:

Hạn chế 1: Sensitivity to Graph Propagation. Nghiên cứu ảnh hưởng của \(p\), over-smoothing và các cấu trúc graph khác nhau.

Hạn chế 2: Robustness to Graph Noise. Tự thiết kế thực nghiệm thêm/xóa cạnh hoặc thêm nhiễu vào node features, rồi theo dõi ACC, NMI, ARI.

Hai vấn đề này có thể chuyển thành thí nghiệm ablation mới khi nhóm tự cài đặt thuật toán, phù hợp với yêu cầu đồ án.

## Kết luận tổng hợp

SAGSC là một phương pháp graph clustering không giám sát, kết hợp graph smoothing và low-rank subspace clustering để tăng khả năng mở rộng, đồng thời sử dụng implicit spectral clustering để giảm chi phí tính toán.

Đóng góp cốt lõi của paper không phải phát minh ra một mô hình GNN phức tạp hơn, mà là đơn giản hóa bài toán bằng một chuỗi phép toán đại số tuyến tính hiệu quả, trong khi vẫn đạt chất lượng phân cụm cao trên các benchmark được thử nghiệm.

Với đồ án, đây là paper có research gap rõ, phương pháp có thể trình bày bằng toán học, kết quả định lượng tốt và có nhiều hướng phản biện. Khó khăn lớn nhất đối với nhóm sẽ nằm ở việc tự cài đặt chính xác pipeline SVD, kernel feature map và spectral clustering, cũng như đánh giá đúng khả năng tổng quát trên dữ liệu mới.
