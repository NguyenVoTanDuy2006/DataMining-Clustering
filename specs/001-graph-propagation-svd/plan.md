# Implementation Plan: Graph Propagation và Truncated SVD

**Feature** `001-graph-propagation-svd` · **Git branch** `master` · **Spec** [spec.md](spec.md)

## Summary

Triển khai hai bước đầu của SAGSC, từ adjacency và đặc trưng node đến nhân tử
`U`. Khang phụ trách các task `06-01`, `06-02`, `07-01`. Trung review
giao diện và kết quả đối chứng trước khi tích hợp.
[Master Checklist v2](../../docs/clustering_master_checklist_02-12_to_11-12_v2.md)

## Technical Context

| Mục | Thiết kế |
| --- | --- |
| Môi trường | Python 3.12, uv, module đặt thẳng trong `src/` |
| Phụ thuộc dự kiến | NumPy cho mảng và SVD đối chứng nhỏ, SciPy ≥ 1.17 cho CSR và PROPACK hỗ trợ PRNG ngoài, pytest cho test phát triển |
| Đầu vào và đầu ra | Đồ thị vô hướng có trọng số không âm, đặc trưng node, số lượt `p`, số hướng `k` và seed. Trả `H` rồi `U` trong bộ nhớ. |
| Kiểm thử | Đồ thị ba node tính tay, ca node cô lập và hai lượt, nghiệm SVD đầy đủ trên ma trận nhỏ, đầu vào lỗi. Kiểm tra riêng nhánh partial SVD. |
| Quy mô | Lưu toán tử lan truyền ở CSR, áp dụng từng lượt lên đặc trưng dense. SVD trên `H` trả các hướng cần thiết. Tránh tạo `S^p` và ma trận hệ số `C`. |
| Phạm vi | Graph propagation và nhân tử SVD. Kernel, spectral, K-Means, ACM end-to-end và benchmark theo các task kế tiếp. |

## Constitution Check

| Nguyên tắc | Trước nghiên cứu | Sau thiết kế |
| --- | --- | --- |
| Cài đặt độc lập | Paper là nguồn công thức. | [Research](research.md) dẫn Eq. (1), Eq. (5) và Algorithm 1, đồng thời ghi rõ lựa chọn solver của nhóm. |
| Kiểm chứng toán | Cần shape và đối chứng độc lập. | [Hợp đồng API](contracts/python-api.md) và [quickstart](quickstart.md) có shape, lỗi và đầu ra cần đo. |
| Khả năng mở rộng | Giữ đồ thị thưa và hệ số ở dạng nhân tử. | Dùng CSR, lặp phép nhân và partial SVD. SVD đầy đủ dùng cho bài toán nhỏ hoặc khi yêu cầu đủ mọi hướng. |
| Tái lập | Cần seed và cùng cấu hình khi so AB3. | Cố định seed, lưu phiên bản môi trường, dùng chung self-loop và chỉ đổi normalization. |
| Bằng chứng | Task Done cần kiểm tra và review. | Plan ghi các test cần chạy. Trạng thái nghiệm thu cập nhật khi có kết quả và review. |

## Project Structure

### Tài liệu đã tạo

- [research.md](research.md) ghi lựa chọn thuật toán và phương án đã cân nhắc.
- [data-model.md](data-model.md) định nghĩa các ma trận và quy tắc dữ liệu.
- [contracts/python-api.md](contracts/python-api.md) mô tả giao diện để ghép pipeline.
- [quickstart.md](quickstart.md) ghi lệnh và kết quả kiểm thử dự kiến.

### Mã nguồn và test dự kiến

```text
src/
  graph.py
  subspace.py
tests/
  test_graph.py
  test_subspace.py
```

`graph.py` nhận `A, X` và trả `H`. `subspace.py` nhận `H` và trả `U`.
Các module nằm thẳng trong `src/` để `model.py` có thể nối hai hàm với bước tạo affinity.
