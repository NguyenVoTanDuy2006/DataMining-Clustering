# Ghi chú đọc SAGSC — Duy

Chakib Fettal, Lazhar Labiod và Mohamed Nadif công bố bài “Scalable Attributed-Graph Subspace Clustering” tại AAAI 2023. Bản paper/paper.pdf có 9 trang, đánh số in từ 7559 đến 7567.

## Bài toán

Đầu vào là đồ thị có thuộc tính: cấu trúc cạnh và vector đặc trưng của từng nút. Mục tiêu là chia các nút thành k cụm theo cả hai nguồn thông tin này. Paper tập trung vào tự biểu diễn (self-expression): biểu diễn mỗi điểm bằng tổ hợp tuyến tính của các điểm khác trong cùng không gian con.

Các cách phân cụm dựa trên tự biểu diễn thường học ma trận hệ số C kích thước n × n, rồi chuyển C thành ma trận affinity để chạy spectral clustering. Bộ nhớ và thời gian tăng nhanh theo số nút. SAGSC dùng làm trơn đặc trưng trên đồ thị trước, sau đó tính một biểu diễn hệ số hạng thấp và affinity ngầm. (pp. 7559–7561)

LSR dùng regularization L2 và tạo grouping effect; các phương pháp self-expressive cổ điển vẫn phải lưu ma trận hệ số kích thước n × n. SGC bỏ phi tuyến của GCN và rút phép truyền về dạng SᵖXW. SAGSC dùng phần truyền lân cận này để tạo biểu diễn ban đầu cho bước tự biểu diễn. (pp. 7560–7561)

## Đầu vào, đầu ra và giả định

- Đầu vào: đồ thị vô hướng G = (V, E, A, X), với A ∈ Rⁿˣⁿ đối xứng và X ∈ Rⁿˣᵈ; số cụm k; ma trận truyền S và bậc truyền p.
- Đầu ra: phân hoạch π gồm k cụm nút.
- Paper giả định biết k. Bài toán tối ưu không dùng nhãn để học biểu diễn, nhưng paper có dùng accuracy để chọn p trong thí nghiệm grid search; phần này cần tách khỏi giao thức không giám sát khi tái hiện. (pp. 7560, 7563, 7565)

## Luồng phương pháp

1. Thêm self-loop: Â = A + I; chuẩn hóa đối xứng S = D̂⁻¹ᐟ² Â D̂⁻¹ᐟ².
2. Lan truyền đặc trưng p bước: H = SᵖX. Đây là dạng SGC, bỏ các phi tuyến và phép biến đổi học được trong GCN; trọng tâm là neighborhood averaging. (pp. 7560–7561)
3. Tìm U gồm k vector kỳ dị trái đầu tiên của H, rồi đặt C = UUᵀ. Ràng buộc UᵀU = I làm C thành ma trận Gram hạng k, thay cho việc tối ưu trực tiếp một ma trận n × n. (p. 7561)
4. Áp dụng feature map Φ theo từng hàng của U: Q = Φ(U), M = QQᵀ. M là affinity đối xứng, không âm. SAGSC không lập M tường minh. (p. 7562)
5. Tính bậc affinity qua Q, chuẩn hóa Q, lấy vector kỳ dị trái của ma trận đã chuẩn hóa, bỏ vector đầu rồi chạy k-means trên k vector tiếp theo. (p. 7562)

## Hai đóng góp chính theo cách mình hiểu

1. Paper kết hợp SGC với self-expression hạng thấp. Sau khi làm trơn đặc trưng, nghiệm tối ưu có thể lấy từ SVD thay vì giải một bài toán có ma trận hệ số n × n. Cách này giữ ý tưởng phân cụm theo không gian con và giảm chi phí trên đồ thị lớn.
2. Paper đưa U qua một quadratic kernel feature map để biểu diễn affinity dưới dạng QQᵀ. Degree và embedding phổ được tính từ Q mà không tạo affinity n × n. Tác giả mô tả đây là implicit subspace clustering và phân tích độ phức tạp của từng bước. (pp. 7561–7562)

## Công thức mình cần giải thích được

Sau khi đặt H = SᵖX, paper chuyển bài toán sang:

    min_U ||H − UUᵀH||²,  với UᵀU = I.

U có k cột trực chuẩn. UUᵀ là phép chiếu trực giao lên không gian do các cột U sinh ra; UUᵀH giữ lại phần của H nằm trong không gian đó. Bài toán chọn không gian k chiều làm phần dư nhỏ nhất. Với phân rã H = LΣVᵀ, chọn k cột của L ứng với k singular value lớn nhất sẽ giữ lại nhiều năng lượng nhất và cho nghiệm tối ưu của phép chiếu hạng k.

Paper không ghi rõ chỉ số của chuẩn trong công thức (5). Cách hiểu trên dùng chuẩn Frobenius cho ma trận; mình cần xác nhận quy ước này khi viết phần suy dẫn. (p. 7561)

## Affinity và spectral embedding

Với Q = Φ(U) ∈ Rⁿˣᵐ, paper dùng M = QQᵀ; một dạng kernel được nêu là mᵢⱼ = (cᵢⱼ + b)². Khi b = 0, M = C ∘ C. Quadratic feature map có m = (k + 1)(k + 2)/2 chiều. (p. 7562)

Khai triển $(x^\top y+b)^2$ cho bốn nhóm hạng tử: $\sum_i x_i^2 y_i^2$, $2\sum_{i<j}x_i x_j y_i y_j$, $2b\sum_i x_i y_i$ và $b^2$. Vì vậy, feature map dùng các cột $x_i^2$, $\sqrt{2}x_i x_j$, $\sqrt{2b}x_i$ và $b$. Eq. (8) như in thiếu hai hệ số căn. Ví dụ, với $x=(1,2)$ và $y=(3,4)$, phần bậc hai của tích vô hướng trong không gian mới là $9+48+64=121$. Phần tuyến tính và hằng cộng thêm $22b+b^2$, đúng bằng khai triển $(11+b)^2$.

Không cần tạo M để tính degree:

    r = Qᵀ1,   d = Qr = M1,   Q̂ = D⁻¹ᐟ²Q.

Khi đó ma trận affinity chuẩn hóa bằng Q̂Q̂ᵀ. Vector kỳ dị trái của Q̂ cũng là vector riêng của Q̂Q̂ᵀ, nên spectral step có thể dùng SVD trực tiếp trên Q̂. Thuật toán lấy các vector kỳ dị thứ 2 đến thứ k+1 rồi chạy k-means trên hàng của embedding. (p. 7562)

## Kết quả và giao thức của paper

Paper dùng sáu bộ dữ liệu: ACM, DBLP, Wiki, PubMed, Amazon Computers và OGBN-arXiv. Tác giả báo cáo clustering accuracy (CA), NMI và ARI; mỗi kết quả là trung bình và độ lệch chuẩn của 10 lần chạy. Bảng runtime ghi thời gian bằng giây. (pp. 7562–7564)

SAGSC đạt kết quả cao nhất ở cả ba metric trên ACM, DBLP và Wiki (Table 3). Trên ba bộ lớn hơn, paper ghi nhận SAGSC tốt nhất ở 8/9 trường hợp và đứng thứ hai ở ARI của Amazon Computers; NMI trên PubMed hòa với S²GC. SAGSC có runtime thấp nhất trong Table 5. Trên OGBN-arXiv, tác giả báo cáo CA 47.8%, cao hơn 14% so với phương pháp kế tiếp. Nemenyi test dùng 24 thứ hạng từ 6 bộ dữ liệu và 4 metric, với confidence 90%; SAGSC nằm một mình trong nhóm đầu. (pp. 7563–7565)

Paper báo cáo kết quả sau grid search theo accuracy. Phần power-selection đề xuất heuristic: xét các p trong {1, 6, …, 96}, chọn p ngay trước elbow đầu tiên; nếu không thấy elbow thì chọn cận trên. Với ACM và DBLP, tác giả thấy elbow tại 6 rồi chọn p = 1; với PubMed không thấy elbow nên chọn p = 96. Đây là điểm cần lưu ý khi so với kế hoạch nhóm, vốn cố định p và không chọn theo nhãn. (pp. 7563, 7565)

## Độ phức tạp

Paper phân tích:

- Lan truyền đồ thị: O(p|E|d).
- SVD ngẫu nhiên của H để lấy k vector: O(nd log k).
- Feature map và degree affinity: O(nm).
- SVD của Q̂: O(nm log k).
- k-means: xấp xỉ O(nk²).

Tổng thời gian được báo cáo là O(p|E|d + n(d + m)log k + nk²); bộ nhớ là O(n(k + d + m)). Với quadratic kernel, m = (k + 1)(k + 2)/2. Các biểu thức này dựa trên giả định và bộ giải mà paper nêu; cần giữ cùng quy ước khi đối chiếu implementation của nhóm. (pp. 7562–7563)

## Câu hỏi cần kiểm tra tiếp

- Công thức (5) dùng chuẩn Frobenius hay một chuẩn ma trận khác? Ký hiệu trong paper không ghi chỉ số.
- Figure 3 có vẻ đặt chuyển vị khác với shape Q ∈ Rⁿˣᵐ trong Algorithm 1. Cần đối chiếu từng phép nhân theo shape trước khi cài.
- Paper viện dẫn NJW nhưng Algorithm 1 chỉ nói chạy k-means trên hàng Z; chưa rõ có chuẩn hóa L2 từng hàng embedding trước k-means không.
- Cần kiểm tra hệ số chính xác của feature map ở công thức (8), nhất là bias b = 1/√2 và các tích chéo, bằng cách so QᵢᵀQⱼ với (uᵢᵀuⱼ + b)².
- Grid search accuracy của paper dùng nhãn để chọn p; kết quả heuristic power nên được báo cáo riêng với kết quả grid search.

## Bản nháp 04-02

### Bối cảnh và bài toán

Trong một mạng trích dẫn, mỗi nút là một bài báo, mỗi cạnh cho biết hai bài có quan hệ trích dẫn và mỗi nút có một vector đặc trưng từ văn bản. Nếu muốn gom các bài theo chủ đề để tìm tài liệu, ta có thể dùng cả nội dung lẫn cạnh. Hai bài cùng hướng nghiên cứu đôi khi dùng từ khác nhau, nhưng các liên kết trích dẫn có thể gợi ra mối liên hệ giữa chúng. Ngược lại, một bài dùng chung phương pháp với nhiều lĩnh vực có thể được trích dẫn bởi các bài khác chủ đề. Khi đó, đặc trưng văn bản giúp bổ sung thông tin mà cạnh chưa nói rõ.

SAGSC xét đồ thị vô hướng có ma trận kề `A`, ma trận đặc trưng nút `X` và số cụm `k` cho trước. Thuật toán dùng `A` và `X` để gán mỗi nút vào một trong `k` cụm mà không dùng nhãn để học biểu diễn. Tác giả làm trơn đặc trưng bằng thông tin từ các nút lân cận rồi áp dụng ý tưởng tự biểu diễn (self-expression). Ý tưởng này giả định rằng vector của một nút có thể được xấp xỉ bằng tổ hợp tuyến tính của các vector cùng không gian con. Khó khăn nằm ở quy mô của đồ thị. Với `n` nút, nếu lưu một hệ số cho từng cặp nút thì chỉ riêng ma trận hệ số đã có `n²` phần tử. [Fettal và cộng sự, AAAI 2023, tr. 7559–7561](https://ojs.aaai.org/index.php/AAAI/article/view/25918).

### Hai phương pháp tiền nhiệm

**Least Squares Regression (LSR).** LSR tìm các hệ số tái tạo mỗi điểm bằng bình phương tối thiểu có phạt L2. Một tính chất của cách làm này là các điểm có tương quan cao có xu hướng nhận hệ số gần nhau khi cùng tham gia tái tạo một điểm. LSR trong thí nghiệm của SAGSC chỉ nhận `X`, nên hai bài báo dùng từ khác nhau sẽ thiếu tín hiệu từ mạng trích dẫn. Nghiệm dạng đóng giúp tính hệ số nhanh hơn, nhưng cách triển khai thông thường vẫn tạo ma trận hệ số `n × n` rồi dựng ma trận độ tương đồng (affinity) để phân cụm phổ. Khi số nút tăng gấp đôi, một ma trận đặc như vậy cần gấp bốn lần bộ nhớ. SAGSC đưa thông tin từ cạnh vào trước bước tự biểu diễn và lưu các nhân tử của ma trận hệ số. [Lu và cộng sự, ECCV 2012, mục 3–4](https://canyilu.github.io/publications/2012-ECCV-LSR.pdf). [Bảng 3 của SAGSC](https://ojs.aaai.org/index.php/AAAI/article/download/25918/25690#page=6).

**Simple Graph Convolution (SGC).** Wu và cộng sự bỏ các hàm kích hoạt giữa các tầng GCN và gộp các ma trận trọng số thành một ma trận `W`. Mô hình phân loại gốc có thể tính trước phần lan truyền `SᵖX`, với `S` là ma trận truyền chuẩn hóa và `p` là số bước. SAGSC giữ phép lan truyền này để tạo đặc trưng đầu vào. Nếu chạy k-means trực tiếp trên `SᵖX`, phép gán cụm dựa vào khoảng cách đến tâm cụm trong không gian đặc trưng đã làm trơn. Hai nhóm có thể khó tách bằng tâm cụm, chẳng hạn khi chúng nằm dọc theo hai hướng khác nhau nhưng có tâm gần nhau. Bước tự biểu diễn của SAGSC khai thác thêm cách các điểm tái tạo lẫn nhau. Việc chọn `p` vẫn có ảnh hưởng vì lan truyền quá nhiều bước có thể làm mờ ranh giới giữa các nhóm. [Wu và cộng sự, ICML 2019, mục 2.2 và 3](https://proceedings.mlr.press/v97/wu19e/wu19e.pdf). [SAGSC, tr. 7560–7562 và 7565](https://ojs.aaai.org/index.php/AAAI/article/view/25918).

### Đóng góp của SAGSC

Về lý thuyết, các tác giả đặt ma trận tự biểu diễn dưới dạng `C = UUᵀ`, trong đó `U` có `k` cột trực chuẩn. Khi đó `UUᵀ` là phép chiếu trực giao hạng `k`. Bài toán tái tạo đặc trưng đã làm trơn quy về việc tìm không gian chiếu làm sai số tái tạo nhỏ nhất. Tác giả lấy `U` từ `k` vector kỳ dị trái đầu tiên của `H = SᵖX`. [SAGSC, tr. 7561, công thức (5)](https://ojs.aaai.org/index.php/AAAI/article/download/25918/25690#page=3).

Về thuật toán, ánh xạ đặc trưng của kernel bậc hai biến mỗi hàng của `U` thành một hàng của `Q`. Ma trận affinity `M = QQᵀ` đối xứng và có các phần tử không âm nhờ kernel. Từ `Q`, thuật toán tính được tổng trọng số của từng hàng và lấy embedding phổ bằng SVD trên `Q` đã chuẩn hóa. Cả `C` lẫn `M` đều được biểu diễn qua nhân tử, nên các bước này tránh lưu hai ma trận đặc kích thước `n × n`. [SAGSC, tr. 7562, công thức (6)–(8) và Thuật toán 1](https://ojs.aaai.org/index.php/AAAI/article/download/25918/25690#page=4).

Về thực nghiệm, tác giả đối chiếu SAGSC với các phương pháp phân cụm trên sáu bộ dữ liệu. Trên OGBN-arXiv, SAGSC đạt CA trung bình 47,8%, so với 41,9% của S²GC, tức hơn 5,9 điểm phần trăm. SAGSC cũng có thời gian chạy trung bình thấp nhất trong các phép so sánh được báo cáo ở Bảng 5. Các số liệu này thuộc bài báo gốc, với `p` được chọn qua grid search theo accuracy. Do đó, khi nhóm chạy với `p` cố định, cần ghi rõ khác biệt trong cách chọn tham số khi đối chiếu kết quả. [SAGSC, tr. 7563–7565, Bảng 4–5](https://ojs.aaai.org/index.php/AAAI/article/view/25918).
