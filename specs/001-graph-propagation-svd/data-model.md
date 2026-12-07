# Data Model: Hai bước đầu SAGSC

Các ma trận dùng cùng thứ tự node. `n` là số node, `d` là số đặc trưng,
`p` là số lượt lan truyền và `k` là số hướng giữ lại.

| Thực thể | Shape và kiểu | Quy tắc |
| --- | --- | --- |
| `A` | `n × n`, ndarray hoặc ma trận/mảng thưa SciPy | Đối xứng, thực, hữu hạn, trọng số không âm. `n > 0`. Chuyển bản làm việc sang CSR. |
| `X` | `n × d`, ndarray | Thực, hữu hạn, `d > 0`. Hàng `i` ứng với hàng `i` của `A`. |
| `Â`, degree, `S` | CSR `n × n`, vector `n`, CSR `n × n` | Degree là tổng hàng sau `A + I`, luôn dương với đầu vào hợp lệ. |
| `H` | `n × d`, ndarray float64 | Kết quả của `p` lượt. Với `p=0`, giá trị bằng `X`. |
| `U` | `n × k`, ndarray float64 | Các cột trực chuẩn, theo thứ tự singular value giảm dần. Mỗi hàng vẫn ứng với một node. |

Luồng xử lý là `(A, X) → H → U`. Luồng chính truyền `U` sang bước affinity.
Khi đối chứng trên ma trận nhỏ, kiểm tra phép chiếu bằng `U @ (U.T @ H)`.
