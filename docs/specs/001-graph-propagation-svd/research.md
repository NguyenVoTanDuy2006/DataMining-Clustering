# Research: Graph Propagation và Truncated SVD

## Lan truyền trên đồ thị

**Quyết định.** Tính `Â = A + I` và vector degree từ tổng hàng của `Â`.
Full dùng `D⁻¹/² Â D⁻¹/²`, còn AB3 dùng `D⁻¹ Â`. Phép cộng tăng cả phần
tử đường chéo đã có thêm 1. Dùng CSR cho adjacency và toán tử chuẩn hóa.
Tính `H` bằng cách áp dụng `S @ H` lặp `p` lần, bắt đầu từ `X`.

**Lý do.** Eq. (1) và phần SGC cho quy ước self-loop và symmetric normalization.
Dùng cùng `Â` cho hai chế độ giúp AB3 chỉ đổi cách chuẩn hóa. CSR giữ cấu trúc
thưa qua các phép nhân với đường chéo. Với đặc trưng dense, chi phí lan truyền
xấp xỉ `O(p × nnz(Â) × d)` sau khi chuẩn hóa.
[Paper, trang 2–3](../../../paper/paper.pdf) · [SciPy sparse arrays](https://docs.scipy.org/doc/scipy/reference/sparse.html)

**Đã cân nhắc.** Tạo `S^p` từ đầu khiến toán tử có thể tăng số phần tử khác
không. Đặt đường chéo bằng 1 làm thay đổi `A + I` khi dữ liệu đã có self-loop.

## Nhân tử từ SVD và hạng số

**Quyết định.** Lấy `k` left singular vectors ứng với singular values lớn
nhất. Trên ma trận có cả hai chiều không quá 64 hoặc khi `k = min(n, d)`,
dùng economy SVD của NumPy. Với phần còn lại, dùng SciPy `svds` với
`solver="propack"`, `which="LM"`, `return_singular_vectors="u"` và
`rng=np.random.default_rng(seed)`.
Sắp kết quả theo singular value giảm dần. Ngưỡng 64 là mặc định thiết kế cho
test và bài toán nhỏ, không phải tham số từ paper.

**Lý do.** Eq. (5) dùng `U Uᵀ H` để chiếu lên không gian sinh bởi `U`.
Algorithm 1 chỉ cần `U` cho bước tiếp theo. Paper phân tích chi phí với randomized
SVD. PROPACK là lựa chọn dự kiến của nhóm, nên cần ghi solver khi tái hiện và
kiểm tra chất lượng lẫn runtime ở pilot. SciPy 1.17 hỗ trợ PRNG ngoài cho
PROPACK, giúp tái lập trong cùng môi trường đã khóa.
[Paper, trang 3–4](../../../paper/paper.pdf) · [SciPy svds](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.svds.html) · [SciPy 1.17](https://docs.scipy.org/doc/scipy-1.17.0/release/1.17.0-notes.html#scipy-sparse-improvements) · [NumPy SVD](https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html)

**Hạng số.** Với `float64`, dùng ngưỡng
`tol_rank = max(n, d) × eps(float64) × sigma_max`. Từ chối khi
`sigma_k <= tol_rank`. Với partial SVD, đây là kiểm tra trên các singular
value do solver tính. Xử lý riêng ma trận toàn 0 và trường hợp solver xác định
được số hướng khả dụng nhỏ hơn `k`. Nếu chưa xác định được hạng do solver
thất bại, báo lỗi tính toán thay vì tự chạy
SVD đầy đủ trên đầu vào lớn. Cùng seed, phiên bản và môi trường là điều kiện
tái lập.

**Kiểm tra bổ sung cho nhánh partial.** Ngưỡng trên `sigma_k` chưa đủ. Phép thử
ngày 2026-12-04 (NumPy 2.5.5, SciPy 1.18.1) trên ma trận 200×100 hạng 1 với
`k=2` cho thấy PROPACK trả singular value giả vượt ngưỡng và `U` không trực
chuẩn ở cả 10 seed. Sau khi qua ngưỡng `sigma_k`, thực hiện lần lượt:

1. Tính singular values của `Uᵀ H` (`k × d`). Từ chối với lỗi `numerical rank`
   (`ValueError`) khi giá trị nhỏ nhất `<= tol_rank`. Vì
   `rank(Uᵀ H) <= rank(H)`, ma trận thiếu hạng không qua được bước này.
2. Kiểm tra `max |Uᵀ U − I| <= 1e-8`. Không đạt thì báo `RuntimeError` vì
   solver không tạo được cơ sở trực chuẩn.

Khi hạng thiếu nhiều (ví dụ hạng 2, `k=10`), PROPACK có thể ném `LinAlgError`
trước khi có giá trị để xét hạng. Trường hợp này là `RuntimeError`, giữ
`LinAlgError` làm nguyên nhân gốc.

Khi có trị suy biến bằng nhau ở biên, kiểm tra trực chuẩn và sai số
tái tạo thay vì yêu cầu một cơ sở cụ thể.
[NumPy matrix_rank](https://numpy.org/doc/stable/reference/generated/numpy.linalg.matrix_rank.html)

**Đã cân nhắc.** Tính SVD đầy đủ cho mọi đầu vào làm tăng chi phí. Randomized
SVD gần cách paper phân tích hơn nhưng thêm một phụ thuộc nếu dùng scikit-learn
ở lát cắt này. Dùng sai số tái tạo và residual để đánh giá nhánh partial,
không so dấu của từng vector.
