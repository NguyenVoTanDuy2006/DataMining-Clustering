# Checklist cá nhân của Khang (TV1)

Trích từ [checklist.md](checklist.md), chỉ gồm 42 task mà Khang là owner. Cập nhật ngày 2026-12-08. Task phụ trợ mà Khang chỉ hỗ trợ (ví dụ 04-05, 06-03) không liệt kê ở đây.

**Quy ước tick.** `[x]` là sản phẩm đã có và kiểm chứng được trong repo (commit, test hoặc tài liệu). Chưa tick là chưa xong hoặc mới xong một phần. Tick ở đây **chưa thay thế** việc review của Trung hoặc Duy; cột *Còn thiếu* ghi rõ chỗ còn chờ. Checklist chung vẫn là nguồn chính thức, chỉ tick ở đó khi có đủ bằng chứng và reviewer.

**Tiến độ: 11/42 đã tick (số này đã cũ, xem mục cập nhật ngay dưới).**

## Cập nhật 08/12 chiều (sau khi pull master và chạy thực nghiệm)

Trên `master`, 06-05, 07-04, 05-03, 05-04, 04-01 và 04-08 đã được tick `[x]` trong `docs/checklist.md`; bảng bên dưới chưa phản ánh điều này.

| ID | Việc đã làm | Còn thiếu (không tick) |
| --- | --- | --- |
| 07-05, 07-06 | Pilot E1 ACM seed 0: 4 phương pháp chạy đủ, không lỗi, metric hữu hạn | Kết quả pilot nằm trong `results/raw/pilot/` (không commit). Pilot AB3 và Wiki chưa chạy riêng |
| 09-01 | E1 ACM: **40/40 run final** (`results/tables/runs_summary.csv`) | **Chưa sync W&B**: `wandb_id` hiện là ID offline, chưa có trên cloud |
| 09-08 | AB3: 20/20 run (10 ACM + 10 Wiki) | Chưa sync W&B; chỉ ghép cặp được trên ACM, thiếu 10 Full Wiki (E1 Wiki, 09-03 của Duy) |
| 09-04 | `01_main_quality.ipynb` có bảng so paper, hình, chẩn đoán, phân tích (ACM + DBLP) | Thiếu Wiki; chưa Run All trên Colab |
| 10-01, 10-03 | Bảng độ lệch tương đối trong notebook 01; hai giả thuyết đã thử (chuẩn hóa feature, grid search `p`) | Nguyên nhân còn lại chưa xác định; cần chạy code tác giả |
| 11-04 | Chương 4 báo cáo có bảng E1, AB3, sai lệch | Còn AB1/AB2, Wiki, code tác giả; báo cáo hiện 6 trang, đề yêu cầu 10 đến 15 |
| 08-08, 09-11, 09-13 | Chưa làm | Vẫn **Blocked**: chưa có môi trường và bằng chứng chạy code tác giả |

**Cảnh báo:** `src/tracking.py: rebuild_csv_summary` ghi đè `runs_summary.csv` chỉ bằng các JSON trong `results/raw/` của máy đang chạy. Chạy `runner.py` trên máy chỉ có một phần raw sẽ xóa các dòng của người khác. Lần chạy này đã xóa 80 dòng của Trung; đã khôi phục bằng cách gộp lại với bản trên `HEAD` theo `run_key` (140 dòng). Kiểm tra `git diff --stat results/tables/runs_summary.csv` sau mỗi lần chạy.

## Bằng chứng đã có

| Sản phẩm | Commit hoặc đường dẫn |
| --- | --- |
| `graph.py`, `subspace.py` và test | `3267d00` (PR #2, đã merge) |
| Đặc tả phương pháp, test công thức | `bba5479` (PR #3, đã merge) |
| Methodology và ghi chú độ phức tạp | `3063141` (PR #3, đã merge); [complexity_Khang.md](research/complexity_Khang.md) |
| `model.py` và test | `4c07816`, nhánh `feature/model`, **chưa merge** |
| Tóm tắt paper viết lại | [Tóm tắt bài báo SAGSC.md](Tóm%20tắt%20bài%20báo%20SAGSC.md), **chưa commit** |

## WP00 — Quản lý và phạm vi

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [x] | 00-01 | 02/12 | Kiểm tra đăng ký SAGSC, lưu PDF gốc | Đã xong, Duy xác nhận |
| [x] | 00-02 | 02/12 | Kiểm kê repo | Đã xong |
| [ ] | 00-03 | 02/12 | Xác nhận phạm vi E1/E2, ba ablation, Cora với nhóm | Chưa có bằng chứng xác nhận |
| [ ] | 00-04 | 02/12 | Chốt phân công, reviewer, lịch, máy benchmark | Chưa |
| [ ] | 00-05 | 11/12 | Cập nhật trạng thái và blocker hằng ngày | Chưa; làm hằng ngày đến 11/12 |
| [ ] | 01-01 | 02/12 | Repo GitHub đủ quyền, public trước khi nộp | Repo đã dùng được; chưa xác nhận public |
| [x] | 01-02 | 02/12 | Thống nhất branch, PR, review, merge | PR #2 đến #6 đã merge, `master` ổn định (214 test qua) |

## WP04 — Nghiên cứu

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [ ] | 04-01 | 02/12 | Đọc toàn paper, ghi công thức khó | **Partial.** Cần tự ghi chú và giải thích một công thức khó; chưa có file riêng của Khang |
| [x] | 04-03 | 03/12 | Graph, SGC, Laplacian, `S^pX`, self-loop, oversmoothing, ví dụ nhỏ | `method_spec.md`, Methodology, Tóm tắt mục 2.3 |
| [x] | 04-04 | 03/12 | Subspace, self-expressive, objective, SVD, `C=UUᵀ`, rank | Methodology (Eckart–Young), Tóm tắt mục 2.3 |
| [ ] | 04-08 | 04/12 | Độ phức tạp thời gian (Khang), bộ nhớ (Trung) | **Partial.** Phần thời gian đã xong; còn đối chiếu Halko et al. và review |

## WP05 — Đặc tả

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [x] | 05-01 | 03/12 | Ký hiệu, shape, objective, pipeline, pseudo-code | `method_spec.md`, `tests/test_method_checks.py`; Duy chưa xác nhận kernel và spectral |
| [ ] | 05-03 | 02/12 | Interface mọi module, cả ba đồng thuận | Khang đã duyệt; **chờ Duy và Trung xác nhận** |
| [ ] | 05-04 | 03/12 | Chốt Full, NoBias, NoAffinityNorm, RandomWalk và tham số | Khang đã duyệt; **chờ Duy và Trung xác nhận** |
| [x] | 05-05 | 03/12 | Nhật ký quyết định kỹ thuật | `method_spec.md` mục 8; DL-06 đến DL-12 chờ Duy xác nhận |

## WP06 — Cài đặt

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [x] | 06-01 | 03/12 | `graph.py` | `3267d00`, 62 test |
| [x] | 06-02 | 03/12 | `subspace.py` | `3267d00`, 61 test |
| [x] | 06-05 | 04/12 | `model.py` | `4c07816`, 33 test qua; **nhánh `feature/model` chưa merge, chưa review** |
| [ ] | 06-09 | 04/12 | Docstring hàm quan trọng cho cả dự án | Phần của Khang đã có; chờ các module còn lại |

## WP07 — Kiểm thử

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [x] | 07-01 | 03/12 | Test graph và SVD | `tests/test_graph.py`, `tests/test_subspace.py` |
| [ ] | 07-04 | 04/12 | Test edge case toàn pipeline | **Partial.** `test_model.py` đã có rank thiếu, zero degree, `k` sai; chưa tổng hợp NaN/Inf và node cô lập ở mức model |
| [ ] | 07-05 | 04/12 | End-to-end trên ACM, Full cộng ba baseline | Chưa chạy ACM thật |
| [ ] | 07-06 | 05/12 | Pilot E1 ba tập và AB3 | Chưa |
| [ ] | 07-08 | 05/12 | Kiểm tra tái lập cùng seed | Chưa |

## WP08 — Cấu hình và khóa

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [ ] | 08-07 | 05/12 | Khóa commit và cấu hình | Chưa; sau pilot |
| [ ] | 08-08 | 05/12 | Môi trường riêng cho code tác giả | **Blocked** |

## WP09 — Chạy thực nghiệm

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [ ] | 09-01 | 06/12 | E1 ACM: 40 run | Chưa có kết quả ACM |
| [ ] | 09-04 | 07/12 | Notebook E1, tổng hợp 120 run | Chưa |
| [ ] | 09-08 | 07/12 | AB3 RandomWalk, 20 run | Chưa |
| [ ] | 09-11 | 07/12 | Đối chiếu code tác giả | **Blocked**; chưa có bằng chứng chạy |
| [ ] | 09-13 | 07/12 | Tích hợp bảng đối chiếu code tác giả vào E1 | **Blocked** |

## WP10 — Phân tích

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [ ] | 10-01 | 08/12 | Bảng E1: paper, code gốc, code nhóm, độ lệch tương đối | Chờ kết quả E1 |
| [ ] | 10-03 | 08/12 | Phân tích sai lệch | Chờ 10-01 |
| [ ] | 10-08 | 08/12 | Bảng claim và evidence | Chờ E1 đến E4 |

## WP11 — Báo cáo

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [ ] | 11-02 | 08/12 | Chương Methodology | **Partial.** Phần graph, subspace, thời gian đã viết; chờ kernel và spectral của Duy |
| [ ] | 11-04 | 08/12 | Chương Experimental Reproduction | **Partial.** Trung có bản nháp; thiếu kết quả E1 |

## WP12 — Nghiệm thu và nộp

| Done | ID | Hạn | Công việc | Trạng thái và còn thiếu |
| --- | --- | --- | --- | --- |
| [ ] | 12-01 | 10/12 | Clone sạch, cài theo README và lockfile, chạy test | Chưa |
| [ ] | 12-02 | 10/12 | Run All notebook 01 và 06 trên Colab | Chưa |
| [ ] | 12-08 | 10/12 | GitHub public, `Report.pdf` ở root, đủ file | Chưa; chưa có `Report.pdf` |
| [ ] | 12-10 | 10/12 | Khóa commit hoặc tag ứng viên | Chưa |
| [ ] | 12-13 | 10/12 | Kiểm thử tái tạo trên Colab | Chưa |
| [ ] | 12-14 | 11/12 | Kiểm tra release cuối | Chưa |

## Việc ưu tiên tiếp theo

1. Merge nhánh `feature/model` (06-05), báo Trung chạy SAGSC cho Cora.
2. Tải ACM và chạy pilot (07-05, 07-06), rồi E1 ACM (09-01) và AB3 (09-08).
3. Bảng so với paper và phân tích sai lệch (10-01, 10-03).
4. Viết thêm báo cáo (cần 10–15 trang) và nhờ Duy, Trung xác nhận 05-03, 05-04.
