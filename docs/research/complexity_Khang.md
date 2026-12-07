# Độ phức tạp thời gian của SAGSC (task 04-08, phần Khang)

Bản nháp ngày 2026-12-05, chưa có người review. Nguồn: mục *Complexity Analysis*,
Algorithm 1, Table 1 và Table 2 (pp. 7562–7563) của `paper/paper.pdf`. Phần bộ nhớ
thuộc Trung, chưa viết ở đây.

Nhãn: **[Paper]** là biểu thức tác giả báo cáo; **[Nhóm]** là phân tích bổ sung của
nhóm.

## 1. Ký hiệu và giả định

| Ký hiệu | Nghĩa |
|---|---|
| `n` | số node |
| `\|E\|` | số cạnh |
| `d` | số chiều đặc trưng |
| `k` | số cụm |
| `p` | số lượt lan truyền |
| `m = C(k+2, 2)` | số chiều feature map bậc hai |
| `I`, `R` | số vòng Lloyd và số lần khởi tạo lại của K-Means |

Giả định: `A` lưu sparse; `X` và `H` dense; `k ≤ min(n, d)`; `m ≤ n`. Đồ thị cho
sẵn nên không tính chi phí dựng đồ thị. Đọc và kiểm tra đầu vào tốn
`O(|E| + n + nd)`.

## 2. Từng bước

| Bước | [Paper] | Cài đặt hoặc phương án của nhóm [Nhóm] |
|---|---|---|
| Dựng `S` | không nêu | `O(\|E\| + n)` |
| `H = S^p X` | `O(p\|E\|d)` | `O(p(\|E\| + n)d)` |
| `U` từ SVD của `H` | `O(nd log k)`, randomized SVD | PROPACK hoặc economy SVD, xem §3 |
| Kiểm tra hạng và trực chuẩn | không có | `O(ndk + (n + d)k²)` |
| `Q = Φ(U)` | `O(nm)` | `O(nm)` |
| `D` và `D^-1/2 Q` | `O(nm)` | `O(nm)` |
| SVD của `Q̂` | `O(nm log k)` | economy SVD `O(nm²)` (đề xuất DL-08, chờ Duy) |
| K-Means trên `Z` | `O(nk²)` | `O(R·I·nk²)` |

Giải thích:

- **Lan truyền.** Không tính `S^p`. Ta nhân `S` với một ma trận `n × d`, lặp `p`
  lần. Mỗi phần tử khác 0 của `S` tốn `d` phép nhân cộng. Self-loop thêm `n` phần tử,
  nên số phần tử khác 0 tối đa là `2|E| + n`.
- **`Q`, `D`.** Mỗi hàng của `Q` có `m` phần tử. Degree tính theo thứ tự
  `r = Qᵀ1` rồi `Qr`, hai phép đều `O(nm)`. Nếu lập `M = QQᵀ` trước thì tốn
  `O(n²m)`.
- **K-Means.** Mỗi vòng tính khoảng cách từ `n` điểm đến `k` tâm trong `k` chiều.
  Biểu thức `O(nk²)` của paper là chi phí một vòng, một lần khởi tạo. Cấu hình dự
  kiến của nhóm có `R = 20`, `I ≤ 300`.

## 3. Chi phí SVD

**[Paper]** Dùng randomized SVD (Halko, Martinsson, Tropp 2011) và ghi `O(nd log k)`.

**[Nhóm]** Biểu thức này là rút gọn:

- Mức `log k` đạt được khi dùng phép chiếu ngẫu nhiên có cấu trúc. Chiếu Gaussian
  thông thường trên ma trận dense tốn `O(ndk)`.
- Còn một số hạng `(n + d)k²` cho phần trực chuẩn hóa và phân rã ma trận nhỏ.
- Cần đối chiếu lại bài của Halko et al. trước khi đưa hai ý trên vào báo cáo.

**Cài đặt hiện tại (`src/subspace.py`)** không dùng randomized SVD:

| Điều kiện | Solver | Chi phí |
|---|---|---|
| `max(n, d) ≤ 64` hoặc `k = min(n, d)` | economy SVD | `O(nd·min(n, d))` |
| còn lại | PROPACK (Lanczos bidiagonalization) | khoảng `O(L·nd + (n + d)L²)` |

`L ≥ k` là số bước Lanczos, phụ thuộc phổ của `H`, nên không có cận `log k`. Sau
nhánh PROPACK còn phép kiểm hạng: tính `UᵀH` tốn `O(ndk)`, SVD ma trận `k × d` tốn
`O(dk²)`.

Hệ quả: **cài đặt của nhóm không đạt `O(nd log k)` như Table 1.** Riêng phép kiểm
hạng đã là `O(ndk)`. Đổi lại, nó phát hiện được singular value giả mà PROPACK trả về
khi ma trận thiếu hạng.

**SVD của `Q̂`.** Economy SVD tốn `O(nm²)`, tức `O(nk⁴)` với feature map bậc hai.
Truncated SVD lấy `k + 1` vector có chi phí cỡ `O(nmk)`. Chọn economy SVD là chấp
nhận chậm hơn để kết quả ổn định, chỉ hợp lý khi `m` nhỏ.

## 4. Tổng

**[Paper]**

```text
O(p|E|d + n(d + m) log k + nk²)
```

**[Nhóm]**, theo cài đặt ở nhánh PROPACK và phương án DL-08:

```text
O(p(|E| + n)d + L·nd + (n + d)L² + ndk + dk² + nm² + R·I·nk²)
```

Cả hai tuyến tính theo `n` và `|E|` khi `d`, `k`, `L`, `p`, `I`, `R` cố định, với
điều kiện `|E|` không tăng theo `n²`.

## 5. Ảnh hưởng của từng tham số

| Tăng | Tác động |
|---|---|
| `n` | mọi bước tăng tuyến tính, không có số hạng `n²` |
| `\|E\|` | chỉ bước lan truyền tăng |
| `d` | lan truyền và SVD của `H` tăng; các bước sau `U` không phụ thuộc `d` |
| `p` | chỉ bước lan truyền tăng, tuyến tính |
| `k` | `m` tăng theo `k²`; SVD của `Q̂` tăng theo `k²` (truncated, `nmk` ~ `k³`) hoặc `k⁴` (economy) |

## 6. Số phép toán theo bậc độ lớn

**[Nhóm]** Thế số từ Table 2 vào biểu thức, bỏ hằng số. Đây không phải thời gian đo
được. `p` lấy theo kế hoạch của nhóm. Giả định cột *Edges* đếm mỗi cạnh vô hướng một
lần; nếu paper đếm cả hai chiều thì cột lan truyền giảm khoảng một nửa.

| Dataset | `m` | `p` | Lan truyền `p(2\|E\|+n)d` | `ndk` | `nmk` | `nm²` |
|---|---:|---:|---:|---:|---:|---:|
| ACM | 10 | 2 | 1.3e8 | 1.7e7 | 9.1e4 | 3.0e5 |
| DBLP | 15 | 2 | 3.3e9 | 5.4e6 | 2.4e5 | 9.1e5 |
| Wiki | 171 | 4 | 6.1e8 | 2.0e8 | 7.0e6 | 7.0e7 |
| OGBN-arXiv | 861 | — | — | 8.7e8 | 5.8e9 | 1.3e11 |

Nhận xét:

- Trên ACM, DBLP, Wiki, lan truyền là số hạng lớn nhất trong bảng. DBLP có đồ thị
  dày (khoảng 30% phần tử của `S` khác 0 theo giả định trên).
- Bảng không có cột K-Means vì `I` thực tế chưa biết. Cận trên với `R = 20`,
  `I = 300` trên Wiki là `R·I·nk²` ≈ 4.2e9, lớn hơn cả lan truyền. Số vòng thực tế
  thường thấp hơn, cần đo.
- Trên OGBN-arXiv (`k = 40`), economy SVD của `Q̂` lớn hơn truncated khoảng 20 lần
  (`m/k`). Nếu mở rộng sang dataset này thì phải xét lại DL-08.
- Với `n = 169 343`, một ma trận dense `n × n` kiểu float64 cần khoảng 229 GB. Đây là
  lý do pipeline không được lập `C` hay `M`.

## 7. So sánh với phương pháp tiền nhiệm

| Phương pháp | [Paper] thời gian | Khác biệt chính |
|---|---|---|
| K-Means | `O(ndk)` | không dùng cạnh |
| LSR | `O(n²k)` | lập ma trận hệ số `n × n` |
| SGC + K-Means | `O(p\|E\|d + ndk)` | cùng bước lan truyền, phân cụm trên `H` |
| SAGSC | `O(p\|E\|d + n(d + m) log k + nk²)` | thêm SVD và kernel, phân cụm trên `Z` có `k` chiều |

- **So với LSR.** SAGSC thay ma trận hệ số `n × n` bằng nhân tử `U` cỡ `n × k`.
- **[Nhóm]** Giải LSR dạng đóng một cách trực tiếp cần giải hệ tuyến tính cỡ `n` (hoặc
  `d` nếu dùng đồng nhất thức Woodbury), tốn hơn `O(n²k)`. Có thể Table 1 chỉ tính
  bước spectral; paper không nói rõ.
- **So với SGC.** Bước lan truyền giống nhau. Phần còn lại là `n(d + m) log k + nk²`
  so với `ndk`. Paper nói khi `m ∈ O(d)` thì hai mô hình cùng độ phức tạp, và `m`
  nhỏ thì SAGSC hiệu quả hơn.
- **[Nhóm]** Lợi thế đó dựa trên mức `log k` của randomized SVD. Với cài đặt hiện
  tại, SAGSC không rẻ hơn SGC về bậc. Khi lan truyền chiếm phần lớn chi phí, hai
  phương pháp sẽ có thời gian gần nhau.

Các nhận xét về thời gian ở đây là suy luận từ biểu thức. Thí nghiệm runtime (E2)
mới là bằng chứng.

## 8. Câu hỏi vấn đáp nên tự trả lời được

1. Vì sao không tính `S^p` trước rồi mới nhân với `X`?
2. Vì sao `r = Qᵀ1` rồi `Qr` cho đúng degree mà không cần `M`?
3. `m` phụ thuộc `k` thế nào, và khi nào kernel trở thành nút thắt?
4. Vì sao cài đặt của nhóm không đạt `O(nd log k)`?
5. `O(nk²)` của K-Means trong paper đã bỏ qua những gì?

## Việc còn lại của 04-08

- Trung: độ phức tạp bộ nhớ.
- Duy: kiểm lại các bước kernel và spectral, quyết định solver cho `Q̂`.
- Khang: đối chiếu Halko et al. (2011), đọc và tự giải thích lại tài liệu này.
