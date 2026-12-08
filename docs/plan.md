# Kế hoạch thực hiện đồ án SAGSC — 02/12–11/12/2026

**Nhóm:** Khang (TV1), Trung (TV2), Duy (TV3)  
**Bài báo:** Scalable Attributed-Graph Subspace Clustering, AAAI 2023  
**Mục tiêu nộp:** 11/12/2026, trước 20:00 (giờ Việt Nam, nếu Moodle mở nộp)  
**Hạn chính thức:** 12/12/2026, 23:59.

## 1. Cơ sở và nguyên tắc

Phiên bản đồng bộ v2 (02/12): kế hoạch này xác định lịch và phân công cho giai đoạn 02–11/12 dựa trên yêu cầu chính thức `requirement.md` và `paper.pdf`. Phạm vi Core Reproduction, bốn dataset, ba baseline và ba ablation được giữ nguyên. Các mốc, giờ công và điều chỉnh người phụ trách dưới đây là đề xuất, không phải xác nhận của nhóm hay giảng viên.

Master Checklist (`checklist.md`) là nguồn chính về task, deadline, owner, effort và dependency. Plan v2 dùng đúng các ID đó; mọi thay đổi cần cập nhật cả hai. Chưa có bằng chứng tiến độ repository tại thời điểm lập kế hoạch. Ngày đầu phải kiểm kê task theo trạng thái `Done / Partial / Not started / Blocked`; task Done có đường dẫn commit, kết quả hoặc sản phẩm và người kiểm tra. Không làm lại sản phẩm đạt yêu cầu. Nếu một công việc đã xong, chuyển thời gian sang công việc còn thiếu trên đường găng. Nếu phạm vi rút gọn và ba ablation chưa được xác nhận, lưu trạng thái xác nhận trong `docs/research/registration.md`, không ghi đã duyệt khi chưa có bằng chứng.

### Phạm vi thực nghiệm

| Mã | Thiết kế | Số run cuối mới | Chủ trì |
|---|---|---:|---|
| E1 | ACM, DBLP, Wiki × SAGSC, K-Means(X), SC(A), SGC+K-Means(A,X) × 10 seed | 120 | Khang |
| E2 | So sánh runtime trên cùng run E1; đối chiếu Table 5 | 0 | Trung |
| E3-AB1 | NoBias, ACM và Wiki × 10 seed; so với Full E1 | 20 | Duy |
| E3-AB2 | NoAffinityNorm, ACM và Wiki × 10 seed; so với Full E1 | 20 | Duy |
| E3-AB3 | RandomWalk, ACM và Wiki × 10 seed; so với Full E1 | 20 | Khang; Duy tổng hợp E3 |
| E4 | Cora × bốn phương pháp × 10 seed | 40 | Trung |
| | Tổng | **220** | |

E3 dùng lại đúng 20 run Full nếu dataset, checksum, code, seed, cấu hình và giao thức khớp; nếu không, chạy thêm 20 run đối chứng, tổng 240. Đối chiếu code tác giả (dự kiến 30 run SAGSC), pilot, warm-up, debug, clean-run tính riêng. Không mở rộng sang toàn bộ 10 baseline, OGBN-arXiv, Nemenyi test hay quét p mới ngoài phạm vi đã chọn.

Yêu cầu bắt buộc của đề bài là ít nhất hai thực nghiệm chính trong Core Reproduction (có thực nghiệm so sánh hiệu năng chính), ít nhất một ablation mới, ít nhất một dataset mới, ít nhất ba độ đo, tự cài đặt thuật toán, đối chiếu paper và code tác giả nếu có, notebook trên Google Colab, W&B và IEEE Report theo cập nhật ngày 08/12. Ba ablation, bốn dataset, mười seed và 220 run là phạm vi kế hoạch nhóm, không phải số lượng bắt buộc do giảng viên ấn định. E1 và E2 là hai câu hỏi thực nghiệm khác nhau nhưng có thể dùng cùng phép chạy nếu giao thức đo thống nhất; cần xác nhận cách chọn phạm vi với giảng viên nếu chưa rõ.

## 2. Phân công cố định và điều chỉnh

| Hạng mục | Khang | Trung | Duy |
|---|---|---|---|
| Nghiên cứu | Attributed graph, SGC, Laplacian smoothing, subspace, orthogonal constraint, SVD, time complexity | Dataset, metrics, giao thức, K-Means, space complexity, experimental settings, đọc Figure 4/5 | Related work (LSR, SGC), polynomial kernel, implicit affinity, spectral clustering, critical analysis |
| Code chính | `graph.py`, `subspace.py`, `model.py` | `data.py`, `metrics.py`, `tracking.py`, runner dùng chung | `kernel.py`, `spectral.py` |
| Baseline | Review SGC | K-Means và SGC+K-Means trong `baselines.py` | SC(A), chủ trì interface và tích hợp `baselines.py` |
| Benchmark E1 | ACM (40 run), tổng hợp E1 | DBLP (40 run) | Wiki (40 run) |
| Thực nghiệm riêng | AB3 (20 run), đối chiếu code gốc | E2, E4 (40 run) | AB1/AB2 (40 run), tổng hợp cả E3 |
| Báo cáo | Problem formulation, graph/subspace, thuật toán, time complexity, E1, AB3, sai lệch | Dataset, metrics, protocol, K-Means, space complexity, E2/E4 | Introduction, related work, contributions, kernel/spectral, critical analysis, AB1/AB2, ghép báo cáo |
| Nghiệm thu | Lead tích hợp, test, E1/AB3 | Đối chiếu số liệu, README, W&B, E2/E4 | Lead báo cáo, Molab, E3, nộp Moodle |

Điều chỉnh so với plan cũ: Duy không phải tự triển khai cả ba baseline và cả ba ablation; Khang chịu trách nhiệm AB3 vì liên quan graph normalization, Trung nhận hai baseline đơn giản và phần space complexity, Duy đặc tả và viết phần kernel/spectral mà mình cài đặt. Các thành viên không ghi đè cùng một file đồng thời: Trung và Duy làm branch riêng cho baseline, Duy review/merge theo interface đã thống nhất. Cả ba vẫn đọc toàn bộ bài báo và hiểu toàn pipeline. Reviewer mặc định: Trung review Khang, Duy review Trung, Khang review Duy; riêng kiến thức liên ngành có thể hỗ trợ nhau.

### Nội dung nghiên cứu và tiêu chí Done

| Mã | Nội dung | Người | Đầu ra cần có |
|---|---|---|---|
| R1 | Problem, motivation, related work, contributions | Duy | Ví dụ thực tế; LSR và SGC: ý tưởng, hạn chế, ảnh hưởng; phân loại đóng góp |
| R2 | Graph representation, GCN/SGC, Laplacian, propagation | Khang | Ký hiệu, shape, self-loop, degree, symmetric vs random-walk, p và oversmoothing, ví dụ nhỏ |
| R3 | Subspace, self-expressive, optimization, orthogonal constraint, SVD | Khang | Hàm mục tiêu, lập luận nghiệm U, ý nghĩa C=UUᵀ, ví dụ tính nhỏ, điều kiện rank |
| R4 | Quadratic kernel, feature map, implicit affinity | Duy | Công thức kernel/bias, số chiều, kiểm tra tích vô hướng và degree ngầm, tránh n×n |
| R5 | Implicit spectral clustering | Duy | D⁻¹/²Q đúng shape, quan hệ SVD và eigenvectors, bỏ vector đầu, lý do chọn k vector tiếp theo |
| R6 | K-Means và evaluation | Trung | Ý nghĩa clustering output, Hungarian ACC, NMI, ARI, xử lý nhãn hoán vị |
| R7 | Complexity and scalability | Khang (time), Trung (space), Duy hỗ trợ | Độ phức tạp từng bước và tổng, so LSR/SGC, giải thích ảnh hưởng n,d,k,p,m; không lập C/M n×n |
| R8 | Experimental evidence | Trung chủ trì, cả ba | Giải thích Table 2–5, Figure 2/4/5; hiểu Nemenyi và heuristic p, không bắt buộc tái hiện |
| R9 | Critical analysis | Duy tổng hợp, cả ba đóng góp | ≥3 điểm mạnh có căn cứ, ≥2 hạn chế, giả định đầu vào, ≥2 hướng mở |

Mỗi phần nghiên cứu ghi trang/công thức nguồn, trả lời làm gì/tại sao/cách hoạt động, có ký hiệu và ví dụ nếu thích hợp. Có thể viết trực tiếp vào bản nháp báo cáo hoặc tài liệu đặc tả hiện có, không bắt buộc tạo thêm chín file. Tất cả nội dung được viết bằng cách diễn đạt của nhóm.

### Sản phẩm kỹ thuật và cấu trúc repo

Giữ package hiện có, không tạo lại thư mục nếu đã có sản phẩm đạt. Bổ sung runner dùng chung trong `src/` hoặc tái sử dụng hàm tương đương.

```text
paper/paper.pdf
src/                          # data, graph, subspace, kernel, spectral, model, baselines, metrics, tracking, runner
configs/experiments.json
tests/test_*.py
notebooks/ipynb/01_main_quality.ipynb
notebooks/ipynb/02_runtime_comparison.ipynb
notebooks/ipynb/03_kernel_ablation.ipynb
notebooks/ipynb/04_new_dataset.ipynb
notebooks/ipynb/05_affinity_normalization_ablation.ipynb
notebooks/ipynb/06_graph_normalization_ablation.ipynb
results/raw/                 # raw + provenance; code tác giả phân biệt stage
results/tables/              # paper_reference.csv và các bảng tổng hợp
results/evidence/            # notebook có output và log kiểm chứng dùng chung
results/figures/
report/                      # LaTeX, references.bib, hình tự tạo
Report.pdf
README.md
pyproject.toml
uv.lock
docs/research/               # manifest, đặc tả, quyết định, audit
docs/submission.md
```

## 3. Lịch thực hiện chi tiết

Bảng dưới đây sinh từ deadline và phân bổ effort của checklist v2. ID được liệt kê ở ngày **hạn nghiệm thu**, không phải ngày bắt đầu; task có nhiều người được liệt kê ở các cột tương ứng, owner chính nằm trong checklist. Thực hiện theo dependency, chuẩn bị song song từ khi đủ điều kiện. `00-05` là công việc hằng ngày (02–11/12, Khang điều phối); effort trong bảng đã phân bổ cho từng ngày. Không phải ấn định tất cả công việc vào buổi cuối của ngày.

Các task 11-02 và 11-03 bắt đầu viết ngay 02–04/12, draft 04/12 và final 08/12; xem bảng giờ làm đã dời sớm ở mục 6; 11-04 viết song song từ khi có kết quả. Đối chiếu code tác giả bắt đầu sau khi bản tự viết tích hợp, setup/pilot 05/12, chạy 06–07/12. Publish bắt đầu 09/12, nghiệm thu 10/12. Các việc Done có bằng chứng được miễn làm lại.

Các bảng 02–07/12 lưu lịch gốc. Lịch mới của 02-01, 02-03 và 02-07 nằm trong mục chuyển Colab ngày 08/12 và trong Master Checklist.

### 02/12 — M1 — Kiểm kê và setup

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 00-01, 00-02, 00-03, 00-04, 01-01, 01-02, 05-03, 04-01; 00-05 (hằng ngày) | 5.40 |
| Trung | 00-02, 00-04, 01-03, 01-04, 01-05, 01-07, 01-08, 01-10, 02-02, 03-01, 04-01 | 6.25 |
| Duy | 00-02, 00-04, 02-01, 02-04, 04-01 | 4.00 |

**Gate:** Kiểm kê và scope, nguồn dữ liệu, repo, môi trường cơ bản, W&B/LaTeX smoke và kiểm tra môi trường notebook, interface. Chốt lịch học/giờ làm.

### 03/12 — M2a — Đặc tả, dữ liệu, module độc lập

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 04-03, 04-04, 05-01, 05-04, 05-05, 06-01, 06-02, 07-01; 00-05 (hằng ngày) | 9.15 |
| Trung | 01-06, 01-09, 03-02, 03-03, 03-04, 03-05, 03-06, 04-07, 05-04, 05-05, 06-06 | 8.00 |
| Duy | 02-03, 02-05, 02-07, 04-05, 04-06, 05-02, 05-04, 05-05, 06-03, 06-04, 07-02 | 11.50 |

**Gate:** Loader đủ bốn tập; clone/cài độc lập; đặc tả và decision log; module toán và unit tests; kiểm tra môi trường notebook và artifact mẫu.

### 04/12 — M2b — Tích hợp, runner, baseline

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 04-08, 06-05, 06-09, 07-04, 07-05; 00-05 (hằng ngày) | 5.15 |
| Trung | 08-10, 08-03, 02-06, 04-08, 04-09, 06-07, 06-09, 07-03, 07-07, 08-01, 08-02, 08-09 | 8.75 |
| Duy | 04-02, 04-08, 04-10, 06-08, 06-09, 07-04, 07-07, 11-01 | 6.25 |

**Gate:** ACM Full + 3 baseline chạy end-to-end, runner/schema/tracking/config, test dữ liệu/metric; paper_reference.csv; draft Introduction, Methodology và Critical Analysis.

### 05/12 — M3 — Pilot và khóa giao thức

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 07-06, 07-08, 08-07, 08-08; 00-05 (hằng ngày) | 3.65 |
| Trung | 07-06, 08-04, 08-05, 08-06 | 3.00 |
| Duy | 07-06 | 1.50 |

**Gate:** Pilot E1–E4, reproducibility; máy, timer, RAM/time budget, commit/config khóa; code tác giả chạy thử thành công hoặc blocker.

### 06/12 — M4a — Main benchmark

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 09-01; 00-05 (hằng ngày) | 1.15 |
| Trung | 09-02 | 1.00 |
| Duy | 09-03 | 1.00 |

**Gate:** 120 final run E1 hợp lệ, máy benchmark tuần tự; thiếu thì ghi blocker và bù trước 07/12.

### 07/12 — M4b — Ablation, Cora, code tác giả

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 09-04, 09-08, 09-11, 09-13; 00-05 (hằng ngày) | 5.40 |
| Trung | 09-05, 09-10, 09-12 | 3.50 |
| Duy | 09-09, 09-06, 09-07 | 2.50 |

**Gate:** 220/240 final run, sáu notebook, đủ đối chứng và code tác giả; thiếu đối chiếu là blocker.

### 08/12 — M5 — Phân tích và khóa số liệu

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 10-01, 10-03, 10-04, 10-08, 11-02, 11-04; 00-05 (hằng ngày) | 8.15 |
| Trung | 10-02, 10-05, 10-06, 11-02, 11-04 | 5.25 |
| Duy | 10-04, 10-07, 11-02, 11-03, 11-04 | 7.00 |

**Gate:** Bảng/figure truy nguồn, relative deviation và phân tích; khóa số liệu, draft đầy đủ các chương.

#### Chuyển notebook sang Colab — cập nhật 08/12

Nhóm chuyển sáu notebook thực nghiệm sang Google Colab theo cập nhật ngày 08/12. GitHub lưu bản .ipynb chuẩn. Mỗi notebook có chế độ đọc kết quả để dựng lại bảng/hình và hướng dẫn chạy lại phần thực nghiệm liên quan. Lưu thông báo xác nhận cùng hồ sơ phạm vi khi có. Giữ [bản đề gốc](requirement.md), vốn ghi Marimo/Molab, để đối chiếu. Các mốc dưới đây bổ sung cho công việc phân tích và báo cáo ở trên. Ước lượng giờ công trong bảng chưa tính phần chuyển đổi.

| Mốc | Phụ trách | Công việc và bằng chứng |
|---|---|---|
| **08/12** | Duy, Trung hỗ trợ môi trường | Rà sáu notebook hiện tại và tạo mẫu E1 .ipynb (02-01). Chạy smoke với mẫu E1 (02-03). Trên runtime CPU mới, xác nhận Python tương thích với pyproject.toml, cài dependency, lấy source theo commit cố định, import module thật từ src/ và chạy thử từ đầu. Ghi commit, phiên bản và log. |
| **08–09/12** | Duy điều phối, Khang và Trung phụ trách notebook tương ứng | Áp dụng setup cho sáu notebook. Tái sử dụng logic đọc kết quả/bảng đang có ở E2 và E4. E1 và các ablation gọi runner khi có đủ module; E2 đọc kết quả E1, AB1–AB3 ghép Full đúng dataset/config/seed, E4 tự chuẩn bị Cora khi chạy lại. Hoàn tất 02-07 bằng cách thử tải dữ liệu và artifact mẫu từ nguồn có thể chia sẻ. |
| **09–10/12** | Duy tổng hợp link, Khang và Trung review theo 12-02–12-07 | Commit sáu notebook và gắn Open in Colab cùng link W&B trong README. Chạy Run all từng notebook từ runtime sạch theo 12-13. Một thành viên khác kiểm tra quyền xem qua link và đối chiếu kết quả, commit, dữ liệu và báo cáo. Ghi rõ notebook còn thiếu run hoặc artifact. |

Cell setup kiểm tra phiên bản Python và dùng đường dẫn tương đối từ root repo. Dữ liệu lấy từ nguồn trong manifest. Lưu CSV, hình và log ở nơi có thể tải lại sau khi kết thúc phiên Colab. Khi cần ghi W&B, dùng secret của người chạy. Chỉ gỡ dependency Marimo và cập nhật lockfile sau khi toàn bộ notebook đã chuyển và repo không còn dùng Marimo.

Ưu tiên kiểm tra setup E1 trước khi chuyển năm notebook còn lại. Khi đọc kết quả, kiểm tra schema, seed, checksum và nguồn run trước khi tổng hợp. Nếu thiếu kết quả thật, ghi rõ tổ hợp thiếu. Smoke và clean run lưu riêng, không tính vào số lượt final.

E2 có thể dùng lại số đo E1 hợp lệ trên máy benchmark đã chốt. Nếu cần đo lại trên Colab, đo tất cả phương pháp đem so sánh trong cùng điều kiện CPU, số luồng, warm-up và timer. Lưu thông tin môi trường từng run.

### 09/12 — M6 — Báo cáo

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 11-07; 00-05 (hằng ngày) | 0.65 |
| Trung | 11-09 | 0.50 |
| Duy | 11-05, 11-06, 11-07, 11-08 | 2.75 |

**Gate:** Report.pdf 10–15 trang IEEE, không TODO; audit số liệu; bắt đầu publish.

### 10/12 — M7 — Clean-run và phát hành

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 12-01, 12-02, 12-08, 12-13, 12-10; 00-05 (hằng ngày) | 3.15 |
| Trung | 12-03, 12-06, 12-07, 12-13, 12-09 | 3.00 |
| Duy | 12-04, 12-05, 12-13, 12-09 | 2.75 |

**Gate:** Clean clone, 6 Run All, tái tạo artifacts, public GitHub/Colab/W&B, README và release candidate.

### 11/12 — M8 — Release cuối, vấn đáp, nộp

| Thành viên | Task ID (hạn trong ngày) | Giờ công quy về deadline |
|---|---|---:|
| Khang | 12-11, 12-14; 00-05 (hằng ngày) | 1.65 |
| Trung | 12-11 | 1.00 |
| Duy | 12-11, 12-12 | 1.50 |

**Gate:** Release cuối kiểm tra lại sau sửa lỗi, vấn đáp, nộp trước 20:00 nếu Moodle mở, lưu bằng chứng.

Nếu Moodle chưa mở hoặc lỗi, lưu trạng thái, liên hệ giảng viên khi cần, kiểm tra đến hạn chính thức 12/12 23:59. Không thêm thực nghiệm ngoài phạm vi vào ngày 11/12.

## 4. Giao thức thực nghiệm chung (kế thừa plan cũ)

- Python 3.12 theo plan, NumPy/SciPy/scikit-learn, W&B, pytest; ghi dependency và phiên bản. Nếu môi trường hiện có khác, kiểm tra đáp ứng Python ≥3.9 và ghi lý do, không đổi vô ích.
- Seed 0–9, cùng k = số lớp benchmark, n_init=20, cố định/công khai SVD config; truyền seed đến mọi bước ngẫu nhiên. Không dùng nhãn để học biểu diễn, công khai giả định biết k.
- ACM p=2, DBLP p=2, Wiki p=4 theo cấu hình ghi trong plan cũ; Cora p=2, k=7 định trước. Đây không phải khẳng định p tối ưu. Cấu hình SGC cùng p với SAGSC là lựa chọn nhóm, không tuyên bố trùng baseline tối ưu paper.
- AB1 đổi duy nhất bias từ 1/√2 sang 0; AB2 bỏ chuẩn hóa degree affinity; AB3 đổi symmetric graph normalization sang random-walk. Giữ nguyên các cấu hình còn lại và tính lại đại lượng phụ thuộc. So sánh Full và biến thể theo cùng seed, dataset và giao thức.
- Mỗi run ghi checksum, method, seed, p, k, b, variant, normalization, SVD/KMeans, commit, environment, ACC/NMI/ARI, runtime, W&B ID, stage và đối chứng nguồn. Không ghi API key vào repo.
- Runtime đo từ dữ liệu đã ở RAM đến nhãn, bao gồm tiền xử lý riêng/propagation/phân rã/clustering, loại đọc ghi file/metric/upload. Cùng máy, số luồng, warm-up; không chạy đồng thời các job có timer. Báo cáo khác biệt với TensorFlow/GPU của tác giả.
- Báo cáo mean ± standard deviation và chênh lệch điểm phần trăm đối với metric dạng %. Độ lệch tương đối = 100 × |group − paper| / |paper|; nếu paper = 0, báo cáo chênh tuyệt đối và relative deviation N/A. Runtime cũng báo độ lệch và giới hạn so sánh. Không đặt ngưỡng 5% tùy tiện. Chốt quy ước seed, NMI average_method, dtype, tolerance, sign/rotation SVD, row-L2 và xử lý rank/zero-degree trong decision log 05-05.
- Chạy code tác giả trong môi trường riêng chỉ để đối chiếu sau khi có bản tự viết; giữ riêng paper values, author-code values, group values. Không sửa code gốc thành implementation của nhóm. Đối chiếu code gốc nằm trong notebook E1 (09-13), không tạo notebook thứ bảy; kết quả raw/W&B phân biệt stage author và final nhóm. Không coi không chạy được là hoàn thành.

## 5. Báo cáo viết song song, không đợi đến 09/12

| Phần | Trang mục tiêu | Người viết chính | Hạn draft |
|---|---:|---|---|
| Abstract | 0.5 | Duy tổng hợp | 09/12 |
| Introduction | 1.5 | Duy; Khang hỗ trợ problem statement | 04/12 |
| Methodology | 4 | Khang: graph/subspace/SVD/time; Duy: kernel/affinity/spectral; Trung: K-Means/space | 04/12 draft, 08/12 final |
| Critical Analysis | 2 | Duy, cả nhóm góp ý | 04/12 draft, 08/12 final |
| Experimental Reproduction | 4.5 | Khang E1/AB3/sai lệch; Trung data/metrics/protocol/E2/E4; Duy baseline và E3 tổng hợp | 08/12 |
| Conclusion | 0.5 | Duy tổng hợp đóng góp cả ba | 09/12 |
| **Tổng** | **13** | | |

Đây là phân bổ gợi ý, không phải yêu cầu cứng từng chương. Tham khảo và phụ lục ngoài 10–15 trang. Nếu viết tiếng Việt, giữ thuật ngữ tiếng Anh ở lần xuất hiện đầu và chú thích. Mọi phần giải thích bằng ngôn ngữ riêng, không chép paper. Mỗi người chịu trách nhiệm sửa nội dung của mình sau review, Duy chỉ ghép và kiểm soát thống nhất, không viết thay phần của người khác.

## 6. Giờ công và đường găng

### Ước lượng từ các task

Giờ công dự kiến được cộng từ cột Effort của checklist v2, bao gồm người hỗ trợ, không tính thời gian máy tự chạy. Đây là ước lượng phần việc nếu chưa thực hiện, không phải giờ đã làm. Bảng theo deadline nhằm chỉ ra ngày dồn tải; những phần nghiên cứu/viết báo cáo phải bắt đầu trước hạn.

| Ngày | Khang | Trung | Duy | Tổng |
|---|---:|---:|---:|---:|
| 02/12 | 5.40 | 6.25 | 4.00 | 15.65 |
| 03/12 | 9.15 | 8.00 | 11.50 | 28.65 |
| 04/12 | 5.15 | 8.75 | 6.25 | 20.15 |
| 05/12 | 3.65 | 3.00 | 1.50 | 8.15 |
| 06/12 | 1.15 | 1.00 | 1.00 | 3.15 |
| 07/12 | 5.40 | 3.50 | 2.50 | 11.40 |
| 08/12 | 8.15 | 5.25 | 7.00 | 20.40 |
| 09/12 | 0.65 | 0.50 | 2.75 | 3.90 |
| 10/12 | 3.15 | 3.00 | 2.75 | 8.90 |
| 11/12 | 1.65 | 1.00 | 1.50 | 4.15 |
| **Tổng** | **43.5** | **40.25** | **40.75** | **124.5** |

Mốc 44/44/45 giờ (133 giờ) của plan trước là ngân sách sơ bộ, không phải kết quả ước lượng theo task. Nếu giờ công mới vượt khả dụng hoặc tải dồn vào một ngày, ngày 02/12 phải xác nhận task đã Done, chuyển phần hỗ trợ/viết nháp sớm, chia lại owner nếu cần và cập nhật cả hai file. Không được giả định cả nhóm chắc chắn đủ thời gian. Giờ review nhẹ đã tính trong effort nhóm; nếu review/debug phát sinh, dùng thời gian dự phòng, không cố ép thời lượng.

### Lịch phân bổ giờ làm đề xuất (đã dời phần chuẩn bị sớm)

Để tránh dồn việc vào deadline, thực hiện trước các phần sau. Đây là phần effort đã có, **không cộng thêm** vào tổng và không thay đổi hạn nghiệm thu trong checklist. Chỉ chuẩn bị/viết nháp trước khi dependency final hoàn tất.

| Ngày bắt đầu trước hạn | Thành viên | Task | Giờ chuyển sớm | Hạn nghiệm thu |
|---|---|---|---:|---|
| 02/12 | Khang | 04-03 | 1.5 | 03/12 |
| 02/12 | Khang | 04-04 | 0.5 | 03/12 |
| 02/12 | Duy | 04-05 | 2 | 03/12 |
| 02/12 | Duy | 04-06 | 1.5 | 03/12 |
| 02/12 | Trung | 04-09 | 1 | 04/12 |
| 02/12 | Trung | 08-10 | 0.5 | 04/12 |
| 04/12 | Khang | 11-02 | 1.5 | 08/12 |
| 04/12 | Trung | 11-02 | 0.5 | 08/12 |
| 04/12 | Duy | 11-02 | 1 | 08/12 |
| 06/12 | Khang | 11-04 | 0.5 | 08/12 |
| 06/12 | Trung | 11-04 | 0.5 | 08/12 |
| 07/12 | Duy | 11-04 | 0.5 | 08/12 |
| 06/12 | Khang | 09-11 | 1 | 07/12 |

| Ngày làm | Khang | Trung | Duy | Tổng giờ công |
|---|---:|---:|---:|---:|
| 02/12 | 7.40 | 7.75 | 7.50 | 22.65 |
| 03/12 | 7.15 | 8.00 | 8.00 | 23.15 |
| 04/12 | 6.65 | 7.75 | 7.25 | 21.65 |
| 05/12 | 3.65 | 3.00 | 1.50 | 8.15 |
| 06/12 | 2.65 | 1.50 | 1.00 | 5.15 |
| 07/12 | 4.40 | 3.50 | 3.00 | 10.90 |
| 08/12 | 6.15 | 4.25 | 5.50 | 15.90 |
| 09/12 | 0.65 | 0.50 | 2.75 | 3.90 |
| 10/12 | 3.15 | 3.00 | 2.75 | 8.90 |
| 11/12 | 1.65 | 1.00 | 1.50 | 4.15 |
| **Tổng** | **43.50** | **40.25** | **40.75** | **124.50** |

**Điều kiện khả thi:** nếu bắt đầu gần như từ đầu, ba ngày 02–04/12 vẫn cần khoảng 7–8 giờ/người/ngày; riêng Duy ngày 03/12 khoảng 8 giờ. Ngân sách cũ 133 giờ chỉ còn 8,5 giờ dự phòng toàn nhóm (Khang 0,5h, Trung 3,75h, Duy 4,25h). Không coi các ước lượng ngắn cho nghiên cứu/đặc tả/cài đặt là bảo đảm với người chưa quen toán hoặc môi trường. Nếu lịch học không cho phép, chỉ có thể đạt mốc bằng việc xác nhận phần đã làm, chia hỗ trợ lại, tăng giờ khả dụng hoặc điều chỉnh phạm vi được phép; không bỏ qua kiểm thử hay yêu cầu bắt buộc. Ngày 05/12 phải kiểm chứng cả thời gian máy cho benchmark và clean-run; máy chạy không được tính như giờ công lao động.

### Ma trận môi trường

| Môi trường | Mục đích | Người chịu trách nhiệm | Hạn nghiệm thu |
|---|---|---|---|
| Local development | Python ≥3.9, plan 3.12, uv/lockfile, package import, test | Trung | 02/12 cơ bản, 03/12 clone độc lập |
| Benchmark | Máy cụ thể, CPU/RAM/threads, warm-up, chạy tuần tự, dự báo thời gian/RAM | Trung | 05/12 |
| Author environment | Dependency tách riêng, original repo/commit, lệnh tái tạo | Khang | 05/12 pilot, 07/12 kết quả |
| Colab | Runtime sạch, import source đúng commit, dependency và nguồn dữ liệu/kết quả truy cập được | Duy | 08/12 smoke, 09/12 tích hợp, 10/12 nghiệm thu |
| W&B | Một project public, authentication, run smoke và schema | Trung | 02/12 smoke, 04/12 schema, 10/12 audit public |
| LaTeX | IEEE template/compiler/bibliography | Duy | 02/12 smoke, 09/12 PDF |
| Clean environment | Fresh clone, tests, Run All, artifact regeneration | Khang điều phối | 10/12 |

### Đường găng

00-03 → 05-03 + 03-06 + WP01 → 05-05 → 06-05/06-08 → 08-02 → 07-05 → 07-06 → 08-06/08-07 → 09-01/02/03 → 09-04/05/09 → 09-06/07/08 và 09-10 → 09-12 → WP10 → 11-08/09 → WP12 → 12-12. Nhánh đối chiếu code tác giả 08-08 → 09-11 → 09-13 cũng chặn nghiệm thu E1 và phân tích sai lệch. E4 có thể chạy ngay sau pilot khi máy rảnh; E2 phụ thuộc E1, E3 phụ thuộc Full hợp lệ. Chi tiết dependency ở checklist; các nhánh không phải toàn bộ task tuần tự.

## 7. Quy tắc theo dõi và xử lý rủi ro

Mỗi issue có ID, người phụ trách, reviewer, phụ thuộc, hạn, effort, sản phẩm, tiêu chí Done, trạng thái và link bằng chứng. Master Checklist v2 giữ ID và trạng thái chính; không tạo hai bảng tiến độ độc lập. Mỗi ngày cập nhật Done/Partial/Blocked; nêu blocker ngay khi phát hiện. Không nghiệm thu bằng lời nói. Tái sử dụng task đã đạt, không tạo tài liệu trùng lặp không cần thiết.

| Rủi ro | Xử lý |
|---|---|
| 04/12 chưa có ACM end-to-end | Tạm dừng final benchmark; cả ba khoanh lỗi bằng ví dụ nhỏ; Khang tích hợp, Trung data/metrics, Duy kernel/spectral |
| Dữ liệu cùng tên khác paper | Ghi rõ manifest/checksum/edge convention; tìm bản phù hợp, nếu thay phải công khai và phân tích |
| Paper/code gốc lệch | Kiểm tra công thức, data, p, SVD, KMeans, seed; không chỉnh tham số dựa trên nhãn để ép khớp |
| 07/12 thiếu run | Ưu tiên E1/E2, ít nhất 1 ablation mới hoàn chỉnh và E4; cắt AB2/AB3 chỉ nếu nhóm thống nhất đổi phạm vi và cập nhật report/README/registration; không bỏ toàn bộ E3/E4 |
| Colab hoặc W&B bị chặn | Thử từ runtime sạch ngày 08/12; lưu kết quả và log ngoài runtime, ghi lỗi truy cập và người xử lý trước nghiệm thu 10/12 |
| Thiếu giờ công | Tận dụng việc đã nghiệm thu; giảm tài liệu nội bộ trùng lặp, không mở rộng benchmark; ưu tiên rubric và sản phẩm bắt buộc |
| Nộp Moodle chưa mở | Duy theo dõi, lưu trạng thái; Khang/Trung kiểm tra độc lập; hạn chính thức không thay đổi |

## 8. Checklist nghiệm thu 10–11/12 (tóm tắt; trạng thái chính ở Master Checklist v2)

- [ ] Phạm vi và đăng ký bài báo được kiểm tra, PDF gốc tại `paper/paper.pdf`.
- [ ] Phần A đủ ví dụ thực tế, ≥2 tiền nhiệm, đóng góp, toàn bộ ký hiệu liên quan, bài toán tối ưu, pipeline tự vẽ, giải thích từng module, tính chất lý thuyết nếu có, thời gian/không gian và so sánh tiền nhiệm.
- [ ] Critical Analysis đủ ≥3 điểm mạnh có căn cứ, ≥2 hạn chế, giả định và ≥2 hướng nghiên cứu.
- [ ] SAGSC tự viết, docstring cho hàm quan trọng, unit test và end-to-end test đạt; không chép code tác giả.
- [ ] E1/E2 có bảng so paper và group, độ lệch tương đối, phân tích sai lệch; E1 có đối chiếu code tác giả (09-11/09-13). Nếu code gốc chưa chạy được, ghi blocker, không tick đã đạt.
- [ ] E3 đủ AB1–AB3 theo phạm vi nhóm (ít nhất 1 là yêu cầu đề bài); câu hỏi, đối chứng, kết quả, kết luận.
- [ ] E4 có Cora và phân tích khả năng tổng quát hóa; ≥3 metric.
- [ ] Run final truy nguồn được, W&B public, số liệu khớp CSV/notebook/PDF.
- [ ] Sáu notebook .ipynb có Markdown từng bước, chạy Run all trên Colab từ runtime sạch và có sáu link Open in Colab.
- [ ] `Report.pdf` root đúng IEEE, 10–15 trang nội dung, ≥5 refs ngoài bài gốc, công thức và caption/tham chiếu đầy đủ, hình tự tạo.
- [ ] README có MSSV/tên, phân công thực tế, môi trường và cách chạy, link dữ liệu, bảng notebook–Colab–W&B, W&B project.
- [ ] GitHub public, dữ liệu lớn có nguồn Hugging Face/Kaggle phù hợp, mã chuẩn bị dữ liệu chạy được từ notebook hoặc import.
- [ ] Cả ba review chéo, giải thích được cả module và kết quả của người khác; vấn đáp thử.
- [ ] Link GitHub đã nộp Moodle, có bằng chứng và kiểm tra độc lập.
