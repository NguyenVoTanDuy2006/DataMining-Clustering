# Python API: Graph Propagation và Truncated SVD

## Graph propagation

```python
propagate_features(adjacency, features, *, p: int, normalization: str = "symmetric")
```

Import dự kiến từ `graph`. Nhận `A, X` theo
[mô hình dữ liệu](../data-model.md). `p` là số nguyên không âm và
`normalization` nhận `"symmetric"` hoặc `"random_walk"`. Hàm trả
`H` dạng ndarray float64, giữ shape và thứ tự node. Đầu vào của caller
được bảo toàn. Cả hai chế độ dùng `A + I`.

## Truncated SVD

```python
fit_subspace(propagated_features, *, k: int, seed: int = 0)
```

Import dự kiến từ `subspace`. Nhận `H` thực, hữu hạn
và khác rỗng. Yêu cầu `1 <= k <= min(n, d)` và seed nguyên không âm. Hàm
trả `U` ndarray float64 có shape `(n, k)`. Người gọi so sánh không gian
con hoặc sai số tái tạo khi thứ tự, dấu hoặc cơ sở trong vùng trị suy biến
gần nhau có thể thay đổi.

## Xác nhận giao diện

Ngày 2026-12-05, Khang xác nhận giao diện trên cùng hai lựa chọn: `adjacency`
phải đối xứng tuyệt đối; `features` và `propagated_features` chỉ nhận ndarray
dense. Chưa có xác nhận của Trung và Duy cho task nhóm `05-03`.

## Lỗi

- `ValueError` cho shape, đối xứng, trọng số, NaN/Inf đầu vào, tham số
  hoặc hạng số không hợp lệ. Thông báo định danh đầu vào hoặc điều kiện lỗi
  như `adjacency`, `p`, `normalization`, `k`, `seed` hoặc `numerical rank`.
- `RuntimeError` khi solver thất bại hoặc một bước không thể tạo kết quả
  hữu hạn từ đầu vào hợp lệ. Giữ nguyên nguyên nhân gốc nếu có exception.
- Thiếu hạng số ở nhánh partial SVD: `ValueError` (`numerical rank`) khi xác
  định được từ kết quả của solver, kể cả qua kiểm tra `Uᵀ H`. Nếu solver ném
  exception trước đó (thường gặp khi thiếu hạng nhiều), `fit_subspace` báo
  `RuntimeError` và không kết luận về hạng.
- `RuntimeError` khi `U` từ solver không trực chuẩn dù đã qua kiểm tra hạng.
