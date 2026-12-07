# Tasks: Graph Propagation và Truncated SVD

**Đầu vào** [Spec](spec.md), [plan](plan.md), [research](research.md), [data model](data-model.md), [hợp đồng Python](contracts/python-api.md) và [quickstart](quickstart.md).

**Phạm vi** Hai bước đầu SAGSC, theo các task nhóm `06-01`, `06-02` và `07-01`. Khang phụ trách, Trung review. [Master Checklist v2](../../docs/clustering_master_checklist_02-12_to_11-12_v2.md)

**Cách đọc** `[P]` đánh dấu task có thể chạy song song khi các điều kiện trước
đó đã xong. Các đường dẫn mã nguồn và test tính từ thư mục gốc.

## Phase 1 — Setup

- [X] T001 Khai báo NumPy và SciPy ≥ 1.17 cho runtime, pytest trong nhóm phát triển ở `pyproject.toml`. Đồng bộ môi trường Python 3.12 bằng `uv sync` và ghi phiên bản đã khóa trong `uv.lock`.

## Phase 2 — Chuẩn bị giao diện

- [X] T002 Review và ghi xác nhận giao diện `propagate_features`, `fit_subspace` trong `specs/001-graph-propagation-svd/contracts/python-api.md` theo task nhóm `05-03`. Đối chiếu kiểu mảng, tham số, mặc định và đầu ra sẽ truyền cho bước affinity.

## Phase 3 — US1: Lan truyền đặc trưng trên đồ thị (P1, MVP)

**Kiểm tra độc lập** Trên đồ thị 3 node, kiểm tra kết quả của cả hai chế độ
với một lượt và đối chứng hai lượt từ toán tử tính tay. Dùng dung sai trong
[quickstart](quickstart.md).

- [X] T003 [P] [US1] Viết test giao diện trong `tests/test_graph.py` cho symmetric mặc định, random-walk, dense/CSR, `p=0/1/2`, node cô lập và đồ thị đã có self-loop. Kiểm tra đầu vào được bảo toàn và xác nhận test chưa đạt trước triển khai.
- [X] T004 [US1] Cài `propagate_features` trong `src/graph.py`. Dùng chung `A + I`, chuẩn hóa ở CSR và lặp theo [research](research.md#lan-truyền-trên-đồ-thị). Áp dụng `A.shape`, `A.dtype` cho bản làm việc, `X.shape`, `X.dtype`, `X.node_order`, `Â.shape`, `Â.dtype`, `degree.shape`, `degree.value`, `S.shape`, `S.dtype`, `H.shape`, `H.dtype` và `H.p_zero` theo [data-model.md](data-model.md).

## Phase 4 — US2: Lấy biểu diễn hạng thấp (P2)

**Kiểm tra độc lập** Với `H = diag(3, 1)` và `k=1`, sai số Frobenius
sau chiếu bằng 1 và `UᵀU ≈ I`. Kiểm tra riêng partial SVD và trường hợp
singular values bằng nhau theo [quickstart](quickstart.md).

- [X] T005 [P] [US2] Viết test giao diện trong `tests/test_subspace.py` cho shape, trực chuẩn, sai số tái tạo, `k = min(n, d)`, trị suy biến bằng nhau tại biên và partial SVD lặp cùng seed. So với economy SVD theo [quickstart](quickstart.md) và xác nhận test chưa đạt trước triển khai.
- [X] T006 [US2] Cài `fit_subspace` trong `src/subspace.py`. Chọn economy SVD hoặc PROPACK theo [research](research.md#nhân-tử-từ-svd-và-hạng-số), truyền seed, sắp singular values giảm dần cùng các cột `U` và trả nhân tử để tránh dựng `C`. Áp dụng `H.shape`, `H.dtype`, `U.shape`, `U.dtype`, `U.orthonormality`, `U.column_order` và `U.node_order` theo [data-model.md](data-model.md).

## Phase 5 — US3: Báo rõ lỗi đầu vào (P3)

**Kiểm tra độc lập** Gọi từng hàm với fixture lỗi riêng. Kiểm tra loại lỗi
và điều kiện được nêu trong thông báo theo [hợp đồng Python](contracts/python-api.md#lỗi).

- [X] T007 [P] [US3] Bổ sung test trong `tests/test_graph.py` cho adjacency sai shape hoặc không đối xứng, trọng số âm, đặc trưng sai shape, NaN/Inf, `p` và normalization không hợp lệ. Bao phủ cả đường trả về sớm khi `p=0`.
- [X] T008 [P] [US3] Bổ sung test trong `tests/test_subspace.py` cho shape rỗng hoặc sai, NaN/Inf, `k` và seed không hợp lệ, ma trận toàn 0, thiếu hạng số và solver thất bại. Ở nhánh partial, bao phủ ma trận 200×100 hạng 1 với `k=2` (`ValueError`), hạng 2 với `k=10` (`RuntimeError` giữ nguyên nhân) và `U` không trực chuẩn từ solver (`RuntimeError`).
- [X] T009 [US3] Hoàn thiện validation và thông báo lỗi trong `src/graph.py` theo [hợp đồng Python](contracts/python-api.md#lỗi). Kiểm tra `A.shape`, `A.dtype`, `A.symmetry`, `A.finiteness`, `A.weights`, `X.shape`, `X.dtype`, `X.finiteness` và độ hữu hạn, tính dương của `degree.value` theo [data-model.md](data-model.md).
- [X] T010 [US3] Hoàn thiện validation, ngưỡng hạng số và lỗi solver trong `src/subspace.py`. Kiểm tra shape và tính hữu hạn của `H` theo [hợp đồng Python](contracts/python-api.md#lỗi), dùng ngưỡng đã ghi trong [research](research.md#nhân-tử-từ-svd-và-hạng-số). Ở nhánh partial, kiểm tra thêm singular values của `UᵀH` và độ trực chuẩn của `U`. Báo lỗi khi không thu được đầu ra hữu hạn từ phép tính.

## Phase 6 — Kiểm thử xuyên suốt và bàn giao

- [X] T011 Bổ sung ca kiểm thử nối `propagate_features` với `fit_subspace` trong `tests/test_subspace.py`. Trên fixture graph của [quickstart](quickstart.md), kiểm tra `U` có shape `(3, 1)` và phép chiếu tái tạo `H` trong dung sai.
- [ ] T012 Chạy `uv run pytest tests/test_graph.py tests/test_subspace.py` theo `specs/001-graph-propagation-svd/quickstart.md`. Lưu kết quả và xác nhận review của Trung trong phần bằng chứng của `specs/001-graph-propagation-svd/tasks.md`.

## Phụ thuộc và thứ tự thực hiện

| Phần | Thứ tự |
| --- | --- |
| Setup và giao diện | T001 → T002 |
| US1 | T002 → T003 → T004 |
| US2 | T002 → T005 → T006. Test với `H` có sẵn nên làm độc lập với US1. |
| US3 | Sau T004 và T006, T007 → T009 cho graph, T008 → T010 cho SVD. Khi bổ sung test, xác nhận failure cho ca còn thiếu hành vi. |
| Bàn giao | T009 và T010 → T011 → T012 |

## Ví dụ làm song song

- **US1 và US2** Sau T002, T003 và T005 có thể cùng bắt đầu. Mỗi task sở hữu
  một file test. T004 theo T003, còn T006 theo T005.
- **US3** Sau khi hai module chạy được với đầu vào hợp lệ, T007 và T008 có thể
  cùng bổ sung fixture lỗi trong hai file test khác nhau.

## Chiến lược triển khai

Nếu làm một mình, hoàn thành **US1 trước** và chạy `tests/test_graph.py`
trên đồ thị 3 node. Tiếp theo làm US2 với ma trận `H` cho sẵn, rồi hoàn thiện
xử lý lỗi ở US3. Cuối cùng kiểm tra chuỗi `(A, X) → H → U` và lưu bằng chứng.

## Bằng chứng nghiệm thu

Ghi lệnh, kết quả pytest, phiên bản NumPy/SciPy và xác nhận của Trung sau T012.

| Mục | Kết quả ngày 2026-12-04 |
| --- | --- |
| Lệnh | `uv run pytest tests/test_graph.py tests/test_subspace.py` |
| Kết quả | 123 passed. Trước khi cài module, cả hai file test lỗi ở bước collection (ImportError). |
| Môi trường | Python 3.12.15, NumPy 2.5.5, SciPy 1.18.1, pytest 9.2.0 (khóa trong `uv.lock`) |
| T002 | Khang xác nhận giao diện ngày 2026-12-05, sau khi T003–T011 đã làm. Đồng thuận cả nhóm (`05-03`) vẫn chờ. |
| T012 | Đã chạy test. **Chờ Trung review** nên chưa đánh dấu xong. |
| Lựa chọn khi cài đặt, Khang đã xác nhận | `A` phải đối xứng tuyệt đối, không dùng dung sai. `X` và `H` chỉ nhận ndarray dense. |
