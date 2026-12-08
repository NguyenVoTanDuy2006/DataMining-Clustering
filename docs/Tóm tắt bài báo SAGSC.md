# Tóm tắt bài báo SAGSC – Scalable Attributed-Graph Subspace Clustering

Bản viết lại ngày 2026-12-08. Tài liệu bám theo cấu trúc Phần A trong [requirement.md](requirement.md) và đối chiếu với [paper/paper.pdf](../paper/paper.pdf). Công thức viết bằng `$...$` và `$$...$$` để GitHub và VS Code hiển thị được.

| Thông tin | Chi tiết |
| --- | --- |
| Bài báo | Scalable Attributed-Graph Subspace Clustering (SAGSC) |
| Tác giả | Chakib Fettal, Lazhar Labiod, Mohamed Nadif |
| Nơi đăng | AAAI 2023 (AAAI-23), trang 7559–7567 |
| Bài toán | Phân cụm node trong đồ thị có thuộc tính, không dùng nhãn |
| Mã tác giả | <https://github.com/chakib401/sagsc> (chỉ để đối chiếu, **không được sao chép**) |

**Cách đánh dấu nguồn.** *[Paper]* là điều paper nói trực tiếp, kèm số trang hoặc công thức. *[Nhóm]* là suy luận hoặc nhận xét của nhóm, paper không nêu.

## 0. Đọc nhanh trong một phút

- **Bài toán.** Cho một mạng (node, cạnh) mà mỗi node có vector đặc trưng. Cần chia node thành $k$ cụm, dùng cả cạnh lẫn đặc trưng.
- **Ý chính.** Trước hết "làm trơn" đặc trưng bằng cách lấy trung bình với láng giềng. Sau đó dùng *subspace clustering*, nhưng thay vì lưu ma trận hệ số khổng lồ $n\times n$, chỉ lưu một nhân tử gọn $n\times k$ lấy từ SVD.
- **Mẹo để vẫn dùng được spectral clustering.** Đưa nhân tử đó qua một *kernel feature map* bậc hai để có affinity không âm mà **không bao giờ dựng ma trận $n\times n$**.
- **Kết quả [Paper].** Tốt nhất ở 17 trong 18 phép so sánh chất lượng của sáu dataset (hòa ở một ô NMI), và nhanh nhất ở cả sáu dataset. Mức nhanh hơn trên nhiều dataset khá nhỏ so với std (xem mục 6).
- **Điểm cần cẩn thận khi cài lại.** Có ba chỗ công thức trong paper không khớp nhau (mục 4.6). Nhóm đã chọn cách xử lý cho từng chỗ, ghi trong [method_spec.md](research/method_spec.md).

---

# Phần A. Đọc hiểu và phân tích

## 1. Bối cảnh và động lực

### 1.1 Bài toán

Một mạng trích dẫn: mỗi node là một bài báo, mỗi cạnh là một lượt trích dẫn, và mỗi node có vector đặc trưng tóm tắt nội dung (ví dụ tần suất từ). Ta muốn gom các bài cùng chủ đề, **không dùng nhãn chủ đề**.

- Chỉ dùng đặc trưng: hai bài cùng chủ đề nhưng dùng từ khác nhau sẽ bị tách.
- Chỉ dùng cạnh: một bài "nền tảng" được trích dẫn ở nhiều lĩnh vực sẽ kéo các lĩnh vực lại với nhau.
- Dùng cả hai thì mỗi nguồn bù khuyết điểm cho nguồn còn lại. Đó là *attributed graph clustering*.

### 1.2 Vì sao khó và vì sao paper ra đời

Paper chỉ ra ba vấn đề **[Paper, tr. 7559]**:

| # | Vấn đề | Hệ quả |
| --- | --- | --- |
| G1 | Nhiều phương pháp dựa trên GCN khá phức tạp | Nhiều tham số, tốn tài nguyên để huấn luyện |
| G2 | Subspace clustering kiểu *self-expressive* phải học ma trận hệ số $C\in\mathbb R^{n\times n}$ | Bộ nhớ và thời gian tăng theo $n^2$ |
| G3 | Sau đó phải dựng affinity $n\times n$ và làm spectral clustering | Thêm một ma trận cỡ $n^2$ và bước phân rã tốn kém |

Paper cho rằng subspace clustering *hợp* với dữ liệu đồ thị: lấy trung bình theo láng giềng làm các điểm gần nhau hơn, nên mỗi điểm dễ được biểu diễn bằng các điểm khác hơn. Lý do chưa ai dùng nhiều là chi phí G2, G3. **Câu hỏi nghiên cứu:** làm sao giữ lợi thế của subspace clustering mà tránh chi phí $O(n^2)$?

> Với 169 343 node (OGBN-arXiv), một ma trận $n\times n$ kiểu `float64` cần khoảng **229 GB**. Đó là lý do cách làm "dựng $C$ rồi dựng $M$" không dùng được ở quy mô này. *[Nhóm, tính từ Table 2]*

### 1.3 Hai phương pháp tiền nhiệm chính

**(a) Least Squares Regression (LSR), một subspace clustering kiểu self-expressive.**

- *Ý tưởng cốt lõi.* Mỗi điểm được viết thành tổ hợp tuyến tính của các điểm khác: $\min_C \lVert X-CX\rVert^2+\Omega(C)$ (Eq. 2). Hệ số lớn nghĩa là hai điểm thuộc cùng một không gian con. LSR dùng phạt $\ell_2$ và tạo "grouping effect": các điểm tương quan mạnh nhận hệ số gần nhau.
- *Hạn chế.* Phải lưu và tính ma trận $C$ cỡ $n\times n$, rồi dựng affinity cỡ $n\times n$ và làm spectral clustering **[Paper, tr. 7559]**. LSR trong thí nghiệm chỉ dùng $X$, không dùng cạnh.
- *Vì sao là bất cập thực tế.* Số node tăng gấp đôi thì bộ nhớ tăng gấp bốn. Trong Table 5 paper chưa chạy các phương pháp subspace cổ điển trên ba dataset lớn (ô "-"). *[Nhóm: có thể vì chi phí, paper không nói lý do]*

**(b) Simple Graph Convolution (SGC), một biểu diễn đồ thị.**

- *Ý tưởng cốt lõi.* Bỏ phi tuyến của GCN, chỉ giữ phép lan truyền $S^pX$ (Eq. 1 và phần sau) **[Paper, tr. 7560]**. Đó là một bộ lọc thông thấp cố định. Với phân cụm, ta chạy K-Means trực tiếp trên $S^pX$.
- *Hạn chế.* K-Means gán node theo khoảng cách đến tâm cụm, nên khó tách các nhóm có tâm gần nhau nhưng kéo dài theo các hướng khác nhau. Nó cũng không khai thác quan hệ "điểm này tái tạo điểm kia". *[Nhóm]*
- *Vì sao là bất cập thực tế.* Trong Table 3, SGC thua SAGSC ở mọi chỉ số (ví dụ ACM: ACC 83,7 so với 93,3).

**Các phương pháp khác paper so sánh.** S²GC (cân bằng bộ lọc thông thấp và thông cao), GIC (tối đa hóa thông tin tương hỗ trong cụm), GCC (tối thiểu hóa sai khác giữa biểu diễn đã tích chập và đại diện cụm). Hai phương pháp sau đưa mục tiêu phân cụm vào lúc học biểu diễn **[Paper, tr. 7560]**.

### 1.4 Đóng góp của paper

| Loại | Đóng góp |
| --- | --- |
| **Kỹ thuật** | Pipeline SAGSC: lan truyền, rồi nhân tử hóa hệ số bằng SVD ($C=UU^\top$), rồi kernel feature map để có affinity hợp lệ, rồi spectral clustering ngầm. Không bước nào dựng ma trận $n\times n$ |
| **Lý thuyết** | Rất ít. Paper **không có định lý hay bổ đề**. Chỉ có nhận xét rằng Eq. (5) giải được bằng SVD, và nhận xét tổng thể rằng quy trình tương ứng với một thuật toán *implicit subspace clustering* **[Paper, tr. 7565]** |
| **Thực nghiệm** | Sáu dataset, so với các phương pháp subspace và các phương pháp đồ thị; kiểm định Nemenyi; heuristic chọn $p$ bằng "elbow" của chỉ số Davies–Bouldin |

---

## 2. Phương pháp đề xuất

### 2.1 Ký hiệu và bài toán hình thức

Đầu vào là đồ thị vô hướng $G=(V,E,A,X)$ với $n$ node. Các ký hiệu dưới đây thống nhất với [method_spec.md](research/method_spec.md).

| Ký hiệu | Kích thước | Ý nghĩa |
| --- | --- | --- |
| $n,\ d,\ k$ | số | số node, số đặc trưng, số cụm (biết trước) |
| $A$ | $n\times n$ | ma trận kề đối xứng, không âm |
| $X$ | $n\times d$ | đặc trưng; hàng $i$ là của node $i$ |
| $\tilde A=A+I_n$ | $n\times n$ | ma trận kề có self-loop |
| $\tilde D$ | $n\times n$ | $\tilde D_{ii}=\sum_j\tilde A_{ij}$, bậc của đồ thị đầu vào |
| $S=\tilde D^{-1/2}\tilde A\tilde D^{-1/2}$ | $n\times n$ | toán tử lan truyền |
| $p$ | số nguyên $\ge 0$ | số lượt lan truyền |
| $H=S^pX$ | $n\times d$ | đặc trưng đã lan truyền |
| $U$ | $n\times k$ | $U^\top U=I_k$ |
| $C=UU^\top$ | $n\times n$ | ma trận hệ số, **không dựng** |
| $\Phi$, $m$ | | kernel feature map và số chiều của nó |
| $Q=\Phi(U)$ | $n\times m$ | feature map áp dụng cho từng hàng của $U$ |
| $M=QQ^\top$ | $n\times n$ | affinity, **không dựng** |
| $D_M=\operatorname{diag}(M\mathbf 1)$ | $n\times n$ | bậc của affinity (khác $\tilde D$) |
| $\hat Q=D_M^{-1/2}Q$ | $n\times m$ | $Q$ đã chuẩn hóa theo bậc |
| $Z$ | $n\times k$ | spectral embedding |
| $\pi$ | | phân hoạch $V$ thành $k$ cụm |

**Bài toán tối ưu.** Paper thay $X$ trong Eq. (2) bằng $H=S^pX$ (Eq. 4), rồi ràng buộc $C=UU^\top$ (Eq. 5, tr. 7561):

$$
\min_{U\in\mathbb R^{n\times k}}\ \lVert H-UU^\top H\rVert_F^2
\quad\text{với}\quad U^\top U=I_k .
$$

*[Nhóm]* Paper không ghi rõ loại chuẩn; ta hiểu là chuẩn Frobenius. Ràng buộc trực chuẩn thay cho số hạng phạt $\Omega(C)$ và loại nghiệm tầm thường $C=I_n$.

### 2.2 Pipeline tổng thể

```mermaid
flowchart LR
    A["A: n×n"] --> G["1. Lan truyền<br/>H = S^p X"]
    X["X: n×d"] --> G
    G -->|"H: n×d"| S["2. Subspace<br/>U = k vector kỳ dị trái<br/>của H"]
    S -->|"U: n×k"| K["3. Kernel<br/>Q = Φ(U)"]
    K -->|"Q: n×m"| P["4. Spectral ngầm<br/>SVD của D^-1/2 Q<br/>lấy vector 2..k+1"]
    P -->|"Z: n×k"| C["5. K-Means"]
    C --> L["nhãn: n"]
```

Hình này vẽ lại ý của Figure 3 và Algorithm 1 trong paper. Hình phục vụ ghi chú; trong báo cáo nhóm phải tự vẽ lại bằng TikZ.

### 2.3 Từng thành phần: làm gì, tại sao, hoạt động thế nào

**Thành phần 1. Lan truyền đặc trưng**

- *Làm gì.* Thay đặc trưng mỗi node bằng trung bình có trọng số của chính nó và láng giềng.
- *Tại sao.* Node cùng cụm thường nối với nhau, nên sau khi trộn, chúng gần nhau hơn trước khi tự biểu diễn.
- *Cách hoạt động.*
  $$S=\tilde D^{-1/2}(A+I)\tilde D^{-1/2},\qquad H=S^pX .$$
  Self-loop làm mỗi node giữ một phần đặc trưng của chính mình và bảo đảm bậc luôn dương. Ta nhân lặp $S$ với $H$ đúng $p$ lần; **không** tính $S^p$ (lũy thừa của ma trận thưa sẽ dày).
- *Ví dụ.* Đường thẳng 3 node, đặc trưng $x=(2,0,4)^\top$. Sau khi thêm self-loop, bậc là $(2,3,2)$ và
  $$Sx=\Bigl(\tfrac{2}{2},\ \tfrac{2+4}{\sqrt{3\cdot 2}},\ \tfrac{4}{2}\Bigr)^\top=(1,\ \sqrt6,\ 2)^\top\approx(1,\ 2{,}45,\ 2).$$
  Node giữa vốn bằng 0 giờ phản ánh cả hai láng giềng.
- *Vai trò của $p$.* $p$ nhỏ thì thiếu thông tin láng giềng. $p$ quá lớn gây *oversmoothing*: biểu diễn các node trở nên giống nhau **[Paper, tr. 7565]**.

**Thành phần 2. Nhân tử không gian con bằng SVD**

- *Làm gì.* Tìm không gian $k$ chiều tái tạo $H$ tốt nhất, thay cho ma trận hệ số $n\times n$.
- *Tại sao.* Chỉ cần lưu $U$ cỡ $n\times k$ thay vì $C$ cỡ $n\times n$.
- *Cách hoạt động.* Vì $UU^\top$ là phép chiếu trực giao,
  $$\lVert H-UU^\top H\rVert_F^2=\lVert H\rVert_F^2-\operatorname{tr}\!\bigl(U^\top HH^\top U\bigr).$$
  Cực tiểu hóa sai số tương đương cực đại hóa vết, và đạt được khi các cột của $U$ là $k$ vector kỳ dị trái ứng với $k$ giá trị kỳ dị lớn nhất của $H$. Sai số nhỏ nhất bằng $\sqrt{\sum_{i>k}\sigma_i^2}$ (định lý Eckart–Young; paper chỉ nói bài toán "giải được bằng SVD", không chứng minh).
- *Lưu ý [Nhóm].* $U$ chỉ xác định đến một phép quay: với $R$ trực giao thì $(UR)(UR)^\top=UU^\top$. Không gian con chỉ duy nhất khi $\sigma_k>\sigma_{k+1}$. $C=UU^\top$ đối xứng nhưng **có thể có phần tử âm**, nên chưa dùng được làm affinity.

**Thành phần 3. Kernel feature map**

- *Làm gì.* Biến $C$ (có thể âm) thành affinity $M$ **không âm**, mà vẫn phân rã được dưới dạng $QQ^\top$.
- *Tại sao.* Spectral clustering đòi affinity đối xứng, không âm. Cách thông dụng $(|C|+|C^\top|)/2$ phải dựng ma trận $n\times n$ (Figure 1).
- *Cách hoạt động.* Với kernel bậc hai có bias $b$, $m_{ij}=(u_i^\top u_j+b)^2$, và ma trận affinity chính là $M=QQ^\top$ với $Q=\Phi(U)$ áp dụng cho từng hàng. Số chiều là $m=\binom{k+2}{2}$. Paper dùng $b=1/\sqrt2$ **[Paper, tr. 7563]**. Feature map đúng (xem mục 4.6 về chỗ paper in thiếu hệ số):
  $$\Phi(x)=\bigl[\,x_1^2,\dots,x_k^2,\ \sqrt2\,x_ix_j\ (i<j),\ \sqrt{2b}\,x_1,\dots,\sqrt{2b}\,x_k,\ b\,\bigr].$$
  Ví dụ $k=3$ cho $m=10$.
- *Tính chất.* $M$ không âm vì là bình phương, và nửa xác định dương vì $M=QQ^\top$. Nó không đổi khi thay $U$ bằng $UR$.

**Thành phần 4. Spectral clustering ngầm**

- *Làm gì.* Tạo embedding $Z$ như NJW spectral clustering làm với $M$, nhưng không dựng $M$.
- *Tại sao.* Dựng $M$ tốn $O(n^2)$ bộ nhớ và eigendecomposition tốn kém.
- *Cách hoạt động.* Bậc của affinity (tổng hàng) tính bằng hai phép nhân ma trận-vector:
  $$D_M=\operatorname{diag}\bigl(Q\,(Q^\top\mathbf 1)\bigr),\qquad \text{chi phí } O(nm).$$
  Sau đó chuẩn hóa và lấy SVD:
  $$\hat Q=D_M^{-1/2}Q,\qquad \hat Q=L\Sigma R^\top .$$
  $Z$ gồm các cột $2,\dots,k+1$ của $L$ (bỏ cột đầu). Vì $\hat Q\hat Q^\top=D_M^{-1/2}MD_M^{-1/2}$, các vector kỳ dị trái của $\hat Q$ chính là các vector riêng của affinity chuẩn hóa của NJW. Giá trị riêng lớn nhất luôn bằng 1, ứng với vector tỉ lệ $D_M^{1/2}\mathbf 1$; vector này chỉ phản ánh bậc nên bị bỏ. *[Nhóm suy ra]*

**Thành phần 5. K-Means.** Chạy K-Means trên các hàng của $Z$ để có $\pi$. Paper không nêu cấu hình K-Means.

### 2.4 Thuật toán (Algorithm 1, viết lại)

```text
Vào: A, X, k, p, kernel feature map Φ
1  H ← S^p X
2  U ← k left singular vectors dẫn đầu của H
3  Q ← Φ(U)
4  r ← Qᵀ·1 ;  D ← diag(Q r)
5  Q̂ ← D^-1/2 · Q
6  Z ← left singular vectors thứ 2 .. k+1 của Q̂
7  K-Means trên các hàng của Z → phân hoạch π
```

### 2.5 Độ phức tạp

**[Paper, tr. 7562]** Từng bước và tổng:

| Bước | Chi phí |
| --- | --- |
| Lan truyền $S^pX$ | $O(p\lvert E\rvert d)$ |
| SVD của $H$ (randomized SVD) | $O(nd\log k)$ |
| Kernel, bậc, chuẩn hóa | $O(nm)$ |
| SVD rút gọn của $\hat Q$ | $O(nm\log k)$ |
| K-Means | $O(nk^2)$ |
| **Tổng** | $O\bigl(p\lvert E\rvert d+n(d+m)\log k+nk^2\bigr)$ |

Với kernel bậc hai, $m=\binom{k+2}{2}=O(k^2)$. Paper nói $k\ll d$ nên tổng gần tuyến tính theo $n$ và $\lvert E\rvert$.

**So sánh với phương pháp trước (Table 1, tr. 7563).**

| Phương pháp | Thời gian | Bộ nhớ |
| --- | --- | --- |
| K-Means | $O(ndk)$ | $O(n(k+d))$ |
| LSR, EnSC, SSC-OMP | $O(n^2k)$ | $O(n^2)$ |
| SGC, S²GC, GCC | $O(p\lvert E\rvert d+ndk)$ | $O(n(k+d))$ |
| **SAGSC** | $O\bigl(p\lvert E\rvert d+n(d+m)\log k+nk^2\bigr)$ | $O(n(k+d+m))$ |

Ý nghĩa: so với các phương pháp subspace cổ điển, SAGSC bỏ được thành phần $n^2$; so với các phương pháp đồ thị, nó ngang bằng khi $m=O(d)$ và có thể rẻ hơn khi $m$ nhỏ.

**Lưu ý [Nhóm]** (chi tiết ở [research/complexity_Khang.md](research/complexity_Khang.md)): các biểu thức trên là chi phí lý thuyết khi dùng randomized SVD. Cài đặt của nhóm dùng solver khác, nên không nhất thiết đạt cùng bậc. Và $O(nk^2)$ của K-Means chỉ là một vòng của một lần khởi tạo.

### 2.6 Ba chỗ cần cẩn thận khi cài lại

Đây là các chỗ nhóm phát hiện khi đối chiếu công thức bằng test trên ma trận nhỏ (`tests/test_method_checks.py`).

| Chỗ trong paper | Vấn đề | Cách nhóm xử lý |
| --- | --- | --- |
| Feature map trong phần thiết lập thí nghiệm (tr. 7563) | Như in, các cột chéo và cột tuyến tính không có hệ số $\sqrt2$, $\sqrt{2b}$. Khi đó $QQ^\top$ **không** bằng $(UU^\top+b)^{\circ2}$ | Dùng hệ số đầy đủ như ở mục 2.3. Test `test_equation_8_as_printed_does_not_reproduce_kernel` chứng minh |
| Algorithm 1, dòng 6, và phần mô tả NJW | Viết $\tilde Q=QD^{-1/2}$. Nhưng $D$ là $n\times n$ còn $Q$ là $n\times m$ nên tích không nhân được | Dùng $D^{-1/2}Q$ (Figure 3 cũng viết $D^{-1/2}\Phi(U)$) |
| Phần mô tả NJW | Paper nói dùng NJW (vốn có bước chuẩn hóa L2 từng hàng), nhưng Algorithm 1 không có bước này | Không chuẩn hóa hàng, theo Algorithm 1. Đây là điểm chưa rõ; nhóm **không khẳng định** tác giả làm vậy |

Mọi quyết định kỹ thuật khác ở [method_spec.md](research/method_spec.md), mục 8.

---

## 3. Phân tích phê bình

### 3.1 Điểm mạnh (có dẫn chứng)

| # | Điểm mạnh | Dẫn chứng |
| --- | --- | --- |
| S1 | **Chất lượng phân cụm cao** | Table 3: tốt nhất ở cả 9 ô trên ACM, DBLP, Wiki. Table 4: 8 trên 9 ô, riêng NMI trên PubMed hòa với S²GC (32,9) và ARI trên Amazon Computers đứng thứ hai. Kiểm định Nemenyi (90%) xếp SAGSC một mình trong nhóm đầu (Figure 5) |
| S2 | **Nhanh** | Table 5: nhanh nhất trên cả sáu dataset, ví dụ OGBN-arXiv 35,64 s so với 37,30 s (SGC), 42,98 s (S²GC), 62,45 s (GCC) và 155,7 s (GIC). Nhanh hơn hẳn các phương pháp subspace: Wiki 1,07 s so với 46,55 s (LSR) và 232,58 s (EnSC) |
| S3 | **Ý tưởng gọn, không huấn luyện mạng** | Chỉ gồm lan truyền, hai phép SVD, một kernel và K-Means. Không có trọng số học được hay lan truyền ngược |
| S4 | **Tránh ma trận $n\times n$ một cách có cơ sở** | Bậc tính bằng $Q(Q^\top\mathbf 1)$ ($O(nm)$) và embedding lấy từ SVD của $\hat Q$. Kết quả của nhóm cũng kiểm lại được bằng test: bậc ngầm bằng tổng hàng của $M$ dựng tường minh |
| S5 | **Ổn định giữa các lần chạy trên nhiều dataset** | Độ lệch chuẩn thường nhỏ (ví dụ DBLP ACC $93{,}1\pm0{,}1$, PubMed $\pm0{,}0$). *[Nhóm]* Wiki lớn hơn ($56{,}0\pm2{,}1$) |

**Cẩn trọng khi dùng S2 [Nhóm].** Trên ACM, 0,40 ± 0,05 s so với 0,44 ± 0,04 s của S²GC: khoảng ±1 std chồng lên nhau, nên chênh lệch không rõ ràng. Paper cũng nói đã tối ưu lại các baseline để chạy trên GPU (tr. 7563), nên thời gian phụ thuộc vào cài đặt và phần cứng.

### 3.2 Hạn chế và điểm yếu

| # | Hạn chế | Loại | Giải thích |
| --- | --- | --- | --- |
| L1 | **Nhạy với $p$** | Paper thừa nhận (tr. 7565) | $p$ nhỏ thì thiếu thông tin, $p$ lớn thì oversmoothing. Heuristic "elbow" (Figure 4) chọn $p=1$ cho ACM, DBLP và $p=96$ cho PubMed. Việc chọn $p$ vẫn là vấn đề mở |
| L2 | **Kết quả báo cáo dùng nhãn để chọn tham số** | Nhóm quan sát | Paper chạy grid search theo accuracy và báo kết quả tốt nhất (tr. 7563). Trong thực tế không giám sát, nhãn không có để chọn $p$. Vì vậy số liệu ở Table 3, 4 có phần "lạc quan" |
| L3 | **Cần biết trước $k$** | Nhóm quan sát | $k$ vừa là số cụm vừa là hạng của $U$. Số cộng đồng thực tế thường không biết |
| L4 | **Chi phí tăng theo $k^2$** | Nhóm quan sát | $m=\binom{k+2}{2}$: Wiki ($k=17$) có $m=171$, OGBN-arXiv ($k=40$) có $m=861$. Chi phí SVD của $\hat Q$ và bộ nhớ của $Q$ tăng theo $m$, tức theo $k^2$ |
| L5 | **Chưa kiểm tra độ bền vững** | Nhóm quan sát | Paper không có thí nghiệm có hệ thống về cạnh thiếu, đặc trưng nhiễu hay đồ thị bị phá |
| L6 | **Chỉ thử một kernel, không có ablation** | Nhóm quan sát | Paper chỉ dùng kernel bậc hai với $b=1/\sqrt2$. Không rõ bias và bước chuẩn hóa theo bậc đóng góp bao nhiêu |
| L7 | **Thiếu bảo đảm lý thuyết** | Nhóm quan sát | Paper không có định lý về việc nghiệm của Eq. (5) có "subspace-preserving" hay phân cụm đúng. Kết luận chủ yếu dựa vào thực nghiệm |

### 3.3 Giả định tiềm ẩn

| Giả định | Có hợp lý không? |
| --- | --- |
| Đồ thị vô hướng, $A$ đối xứng không âm | Hợp lý với mạng trích dẫn; đồ thị có hướng phải đối xứng hóa trước |
| **Homophily**: node nối nhau thường cùng cụm | Điều kiện cốt lõi để làm trơn có ích. Với đồ thị heterophily, làm trơn trộn lẫn các cụm |
| Đặc trưng là vector số, dense | Hợp với đặc trưng dạng bag-of-words có chiều thấp; chi phí SVD của $H$ tăng với $d$ |
| Một không gian con **toàn cục hạng $k$** đủ phân biệt $k$ cụm | Giả định mạnh: $U$ có đúng $k$ cột. Nếu cụm cần nhiều chiều hơn, hoặc cụm lệch cỡ lớn, $k$ vector hàng đầu có thể bị cụm lớn chi phối |
| Biết trước $k$ | Xem L3 |
| Một giá trị $p$ chung cho cả đồ thị | Không phản ánh việc các vùng khác nhau của đồ thị cần mức làm trơn khác nhau |

### 3.4 Hướng phát triển

1. **Chọn $p$ và $k$ không dùng nhãn.** Dùng chỉ số trong (ví dụ Davies–Bouldin, đã có trong paper) hoặc độ ổn định giữa các lần chạy; kiểm tra trên đồ thị ngoài benchmark.
2. **Làm trơn thích ứng với heterophily.** Thay $S^p$ bằng bộ lọc kết hợp thông thấp và thông cao như S²GC, hoặc trọng số cạnh thích ứng, rồi so sánh với SAGSC trên đồ thị heterophily.
3. **Kernel khác và xấp xỉ feature map.** Paper tự đề cập Nyström hoặc polynomial count sketch cho kernel bậc cao hoặc RBF khi $m$ trở thành siêu tham số **[Paper, tr. 7562]**. Có thể nghiên cứu $m$ nhỏ hơn mà giữ chất lượng.
4. **Đo độ bền vững.** Thêm hoặc xóa cạnh, nhiễu đặc trưng, rồi theo dõi ACC, NMI, ARI.

Ba ablation của nhóm (AB1 bỏ bias, AB2 bỏ chuẩn hóa affinity, AB3 chuẩn hóa random-walk) trả lời một phần cho L6 và L1; xem [plan.md](plan.md).

---

# Phần B. Thực nghiệm của paper (để đối chiếu khi tái hiện)

## 4. Thiết lập thí nghiệm [Paper, tr. 7563–7564]

**Dataset (Table 2).**

| Dataset | Node | Cạnh | Đặc trưng | Số lớp |
| --- | ---: | ---: | ---: | ---: |
| ACM | 3 025 | 16 153 | 1 870 | 3 |
| DBLP | 4 057 | 2 502 276 | 334 | 4 |
| Wiki | 2 405 | 14 001 | 4 973 | 17 |
| Amazon Computers | 13 381 | 259 159 | 767 | 10 |
| PubMed | 19 717 | 64 041 | 500 | 3 |
| OGBN-arXiv | 169 343 | 1 327 142 | 128 | 40 |

**Phương pháp so sánh.** K-Means, LSR, EnSC, SSC-OMP, k-FSC (chỉ trên dataset nhỏ), SC (chạy trên $A$), SGC, GIC, S²GC, GCC.

**Độ đo.** ACC (clustering accuracy), NMI, ARI. Kiểm định Nemenyi dùng thêm clustering F1.

**Giao thức.** Chạy 10 lần, báo cáo trung bình ± std. Phần cứng gốc: GPU 12 GB, RAM 12 GB, cài đặt bằng TensorFlow. Hyper-parameter của baseline lấy theo tác giả của chúng khi có, còn lại chạy grid search theo accuracy. SAGSC dùng kernel bậc hai với $b=1/\sqrt2$ và grid search trên $p$.

## 5. Kết quả chính (Table 3, 4; số liệu của paper, không phải của nhóm)

| Dataset | ACC (%) | NMI (%) | ARI (%) | Thứ hai về ACC |
| --- | ---: | ---: | ---: | --- |
| ACM | 93,3 | 75,1 | 80,9 | GCC 91,3 |
| DBLP | 93,1 | 78,1 | 83,2 | GCC 91,8 |
| Wiki | 56,0 | 53,5 | 34,1 | GCC 53,7 |
| Amazon Computers | 69,0 | 58,2 | 48,2 | GCC 67,6 |
| PubMed | 71,1 | 32,9 | 34,1 | S²GC 71,0 |
| OGBN-arXiv | 47,8 | 47,1 | 38,4 | S²GC 41,9 |

- Trên OGBN-arXiv, ACC cao hơn S²GC 5,9 điểm phần trăm, tức khoảng **14% tương đối** ($47{,}8/41{,}9\approx1{,}14$), khớp với câu "14% improvement" của paper.
- Ngoại lệ: ARI trên Amazon Computers là 48,2 so với 49,5 của S²GC; NMI trên PubMed hòa ở 32,9.
- Trên ACM, K-Means (chỉ dùng $X$) đã đạt 87,8; DBLP thì SC (chỉ dùng $A$) đạt 91,0, cao hơn SGC. Tức đặc trưng hoặc cạnh riêng lẻ đã mạnh ở một số dataset. *[Nhóm đọc từ Table 3]*

## 6. Thời gian chạy (Table 5, giây)

| Method | ACM | DBLP | Wiki | PubMed | Computers | OGBN-arXiv |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SGC | 0,56 | 0,19 | 1,68 | 1,18 | 1,00 | 37,30 |
| S²GC | 0,44 | 0,23 | 1,56 | 0,82 | 1,33 | 42,98 |
| GCC | 1,73 | 0,33 | 1,66 | 1,26 | 1,92 | 62,45 |
| **SAGSC** | **0,40** | **0,18** | **1,07** | **0,79** | **0,88** | **35,64** |

Ở nhiều dataset khoảng cách so với SGC hoặc S²GC nhỏ so với độ lệch chuẩn (xem mục 3.1).

## 7. Chọn $p$ [Paper, tr. 7565]

Paper đề xuất heuristic: xét $p\in\{1,6,11,\dots,96\}$, vẽ chỉ số Davies–Bouldin theo $p$, rồi chọn $p$ ngay trước "elbow" đầu tiên; không có elbow thì lấy cận trên. Kết quả: ACM, DBLP chọn $p=1$; PubMed chọn $p=96$. Chênh lệch accuracy so với $p$ tốt nhất là 0,23 (ACM) và 0,02 (PubMed); DBLP chọn đúng $p$ tốt nhất.

## 8. Đối chiếu với yêu cầu đồ án

Yêu cầu Phần B trong [requirement.md](requirement.md): tự cài đặt (không sao chép mã tác giả), tái hiện ít nhất hai thực nghiệm chính, có bảng so sánh số paper với số của nhóm và độ lệch tương đối, phân tích sai lệch, ít nhất một ablation tự thiết kế, ít nhất một dataset mới, và ít nhất ba độ đo.

Nhóm chọn phạm vi cốt lõi: ACM, DBLP, Wiki làm thực nghiệm chính (E1), Cora làm dataset mới (E4), ba ablation (AB1–AB3). Chi tiết ở [plan.md](plan.md) và [checklist.md](checklist.md).

Lưu ý khi so với paper: nhóm cố định $p$ thay vì chạy grid search bằng nhãn như paper, nên khi so với Table 3 phải nêu rõ khác biệt giao thức này.

---

## 9. Kết luận

SAGSC là phương pháp phân cụm đồ thị không giám sát, ghép làm trơn đặc trưng trên đồ thị, subspace clustering hạng thấp và spectral clustering ngầm. Đóng góp cốt lõi là **đơn giản hóa**: chuỗi các phép đại số tuyến tính (lan truyền, SVD, feature map, SVD, K-Means) thay cho mạng nơ-ron và ma trận $n\times n$, mà vẫn đạt chất lượng cao trên các benchmark paper thử.

Với đồ án, khó khăn nằm ở việc tái hiện chính xác các chi tiết paper chưa nói rõ: hệ số feature map, phía chuẩn hóa $D^{-1/2}$, có hay không chuẩn hóa hàng, chọn $p$, cấu hình K-Means, và dùng solver SVD nào. Các điểm này đã được ghi vào nhật ký quyết định trong [method_spec.md](research/method_spec.md).
