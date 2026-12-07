# Quickstart: Kiểm tra hai bước đầu SAGSC

Chạy từ thư mục gốc sau khi các module, test và phụ thuộc trong
[plan](plan.md) đã được triển khai. Cần Python 3.12 và uv.

```powershell
uv sync
uv run pytest tests/test_graph.py tests/test_subspace.py
```

| Kịch bản | Kết quả mong đợi |
| --- | --- |
| Đường thẳng 3 node, `X = [[2], [0], [4]]`, `p = 1` | Symmetric trả `[1, 6/√6, 2]`, random-walk trả `[1, 2, 2]`. So dense và CSR trên cùng đồ thị. |
| Self-loop, node cô lập, `p = 0` và `p = 2` | Đường chéo đã có tăng thêm 1. Node cô lập giữ feature. Không lượt cho kết quả bằng `X`. Hai lượt khớp phép nhân hai lượt từ toán tử đối chứng. |
| `H = diag(3, 1)`, `k = 1` | `UᵀU ≈ I`. Sai số Frobenius giữa `H` và phép chiếu bằng 1. Với `k = 2`, sai số bằng 0 trong dung sai. |
| Từ graph đến subspace | Trên đồ thị ba node và một feature ở trên, gọi `fit_subspace(H, k=1)`. `U` có shape `(3, 1)` và phép chiếu tái tạo `H` trong dung sai. |
| Nhánh partial SVD | Dùng ma trận đối chứng lớn hơn 64 theo ít nhất một chiều, với `k < min(n,d)` và phổ tách biệt. So sai số tái tạo với economy SVD, kiểm tra trực chuẩn và chạy lại cùng seed. |
| Singular values bằng nhau | Với `H = diag(5, 3, 3, 1)` và `k = 2`, năng lượng giữ lại `‖UᵀH‖²_F` bằng 34 trong dung sai. |
| Dữ liệu lỗi | Bao gồm shape sai, NaN/Inf, `p < 0`, `k` ngoài miền và `k` lớn hơn hạng số. Kiểm tra theo [hợp đồng lỗi](contracts/python-api.md#lỗi). |

Dùng `rtol=1e-8` và `atol=1e-10` cho kỳ vọng tính tay và trực chuẩn trên
fixture `float64` có giá trị cỡ đơn vị. Với fixture partial có phổ tách biệt,
so sai số tái tạo với đối chứng trong `rtol=1e-6`, `atol=1e-10`. Khi singular
values bằng nhau tại biên, dùng sai số tái tạo và trực chuẩn để nghiệm thu.
