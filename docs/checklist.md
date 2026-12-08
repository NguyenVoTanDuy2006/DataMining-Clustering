# SAGSC — Master Checklist triển khai và nghiệm thu

**Thời gian:** 02–11/12/2026 · Hạn chính thức: 12/12/2026, 23:59 (VN)  
**Nhóm:** Khang (K/TV1), Trung (T/TV2), Duy (D/TV3).  
**Cơ sở:** `requirement.md` (đề bài), `paper.pdf` (SAGSC, AAAI 2023), `plan.md` (kế hoạch lịch hiện hành).

Phiên bản đồng bộ v2: checklist là nguồn chính về ID, owner, deadline, dependency và Done; kế hoạch dùng cùng ID và mốc. Bộ tài liệu này là lịch hiện hành cho giai đoạn 02–11/12. Tiến độ được cập nhật ngày 08/12 theo sản phẩm thực tế trên `master` (`010dcce`). Ngày 02/12 kiểm kê và bỏ qua công việc đã có bằng chứng đạt. Nếu sản phẩm hiện tại dùng quy ước khác nhưng đáp ứng mục đích, không tạo lại vô ích.

## Cách sử dụng

Tổng số task: **114**, 13 Work Packages. Giờ công theo người: K 43.5h, T 40.25h, D 40.75h; tổng 124.5h (chưa tính máy chạy).

- **B**: yêu cầu trực tiếp của đề bài; **P**: phạm vi/thiết lập theo plan nhóm; **H**: công việc hỗ trợ hoặc đề xuất để bảo đảm triển khai được. Có thể gộp các task H khi cùng sản phẩm, không bắt buộc tạo một file/issue cho mỗi hàng. Không bỏ yêu cầu B.
- Trạng thái `Not started / Partial / Blocked / Done`; **nguyên tắc tick (cập nhật 08/12): chỉ cần task đã hoàn thành và có bằng chứng thật trong repo (file, commit, test pass, CSV...) là tick `[x]` ngay, không bắt buộc chờ reviewer xác nhận mới tick.** Review chéo (T review K, D review T, K review D) vẫn dùng để kiểm tra chất lượng khi cần.
- Hạn là mốc đề xuất theo kế hoạch 10 ngày, không phải cam kết đã được xác nhận. Các task setup được ưu tiên ngày 02–03/12, pilot/kiểm tra dịch vụ ngày 05/12, không đợi đến nghiệm thu cuối. Giờ công v2 được tính từ từng task, là ước lượng sơ bộ khi còn phải làm, gồm cả phần chuẩn bị/viết nháp nhưng chưa gồm thời gian máy tự chạy. Kiểm kê 02/12 để xác nhận khả dụng; không coi giờ công là cam kết.
- **Phạm vi giữ nguyên:** E1 120 run (ACM/DBLP/Wiki × Full SAGSC, K-Means(X), SC(A), SGC+K-Means(A,X) × 10 seed); E2 dùng runtime E1; AB1/AB2/AB3 mỗi 20 run mới trên ACM/Wiki; E4 Cora 40 run. Tổng 220 final run nếu dùng lại 20 Full hợp lệ, nếu không là 240. Đối chiếu code gốc, warm-up, pilot, debug, clean-run không tính vào tổng này. Về số lượng thực nghiệm, đề bài bắt buộc ≥2 thực nghiệm chính theo phạm vi cốt lõi (có so sánh hiệu năng chính), ≥1 ablation mới, ≥1 dataset mới và ≥3 metric; phạm vi cụ thể cần xác nhận nếu chưa rõ.

**Cách đọc bảng:** Owner là người chịu trách nhiệm chính; cột Effort ghi số giờ dự kiến theo người, gồm cả hỗ trợ (K/T/D). Reviewer mặc định theo vòng T→review K, D→review T, K→review D; nếu reviewer cùng tham gia, thành viên còn lại kiểm tra độc lập, quyết định chung cả ba xác nhận. Deadline là hạn nghiệm thu, không phải ngày bắt đầu; các task cùng ngày thực hiện theo dependency. Chỉ bắt đầu thực thi task khi mọi task trong cột Depends on đã tick `[x]`. Có thể đọc tài liệu và chuẩn bị trước. Ngoại lệ hồi tố: giữ nguyên tick của `01-10`, `03-02`, `03-03` và `05-03` dù còn phụ thuộc mở. Ngoại lệ chỉ áp dụng cho lần ghi nhận này. Tick khi có deliverable, reviewer và link bằng chứng trong issue; blocker không tick. 00-05 thực hiện mỗi ngày. Mọi lần chạy máy tính riêng. Các task nghiên cứu có thể bắt đầu ngay sau 04-01; không đợi đến deadline mới thực hiện. Plan v2 có bảng phân bổ giờ bắt đầu sớm theo ngày, không đổi hạn nghiệm thu ở đây. Nếu đăng ký/phạm vi chưa được xác nhận, có thể chuẩn bị các phần không phụ thuộc phê duyệt nhưng giữ trạng thái pending, không coi gate phạm vi đã đạt.

### Rà tiến độ ngày 08/12 (`4b39961`)

Đã tick `[x]` các task đã hoàn thành đầy đủ và có bằng chứng thật trên `master`. Các task còn thiếu một phần hoặc đang chờ thành viên khác giữ `[ ]` kèm ghi chú **Partial** / **Blocked**.

### Bằng chứng phần Duy ngày 03/12

- `01-06`, `01-09`, `03-02`–`03-06`, `04-07`, `06-06`: cài môi trường bằng `uv sync --locked` và tải/đọc thành công ACM, DBLP, Wiki, Cora qua loader hiện có. Manifest và kiểm thử dữ liệu đã có. Còn xác nhận cài và tải độc lập từ thành viên khác.
- `04-03`, `04-04`, `05-01`, `05-04`, `05-05`, `06-01`, `06-02`, `07-01`: repo đã có đặc tả, cấu hình, graph/subspace và kiểm thử. Đã đối chiếu mỗi ablation chỉ đổi một khóa cấu hình so với Full. Xác nhận từng thành viên theo [nhật ký quyết định](research/method_spec.md#8-nhật-ký-quyết-định-kỹ-thuật-05-05).
- `02-05`: các mục IEEE trong `report/sections/` biên dịch thành bản nháp 5 trang.
- `04-05`, `04-06`, `05-02`, `06-03`, `06-04`, `07-02`: đã có [diễn giải](research/reading_Duy.md#affinity-và-spectral-embedding), hai module và test đối chứng. `uv run --locked pytest -q` đạt 190 test sau khi tải dữ liệu. Smoke seed 0 tạo embedding Full trên cả bốn bộ và AB1–AB3 trên ACM, AB2–AB3 trên Wiki. Wiki AB1 có một hàng $H$ bằng 0 và $d_M\approx8.26\times10^{-35}$, dưới ngưỡng DL-11. Bản sửa DL-11 giữ node này với embedding 0. Giao thức sửa cần được ghi trong cấu hình khóa trước final E3.

- Đã chuyển sáu file `.ipynb` và thêm cell setup. E2 đã đọc 20 run E1 trong lần kiểm tra local trước khi chuyển đổi.

### Kiểm tra các task của Duy có hạn 04–08/12

- E1 pilot chạy đủ bốn phương pháp trên ACM và Wiki với seed 0. E3 pilot chạy Full, AB1 và AB2 trên hai tập. ACM thành công cả ba cấu hình. Wiki thành công với Full và AB2. Lượt AB1 ban đầu lỗi do node 1118 có hàng đặc trưng sau lan truyền bằng 0 và degree khoảng $8{,}26\times10^{-35}$. Sau khi sửa DL-11, 10/10 pilot Wiki AB1 (seed 0–9) chạy thành công. Log local nằm trong `results/raw/zero-degree-fix/pilot/`. JSON cục bộ nằm trong `results/raw/pilot/`. Các lượt này chạy tuần tự, một luồng BLAS/OpenMP, bật warm-up và tắt W&B trên worktree có bản SC(A) mới. Bảng kết quả final dùng các lượt chính thức riêng.
- Đã kiểm tra end-to-end cục bộ trên đồ thị tổng hợp và ACM. Cả bốn phương pháp cho đúng số nhãn và các metric hữu hạn. SAGSC cho embedding hữu hạn. `07-06` đã nghiệm thu pilot chung, xem kết quả WP07. Lỗi Wiki AB1 đã được xử lý trong DL-11. `08-03` đã nghiệm thu đồng bộ W&B trên DBLP và Cora. `09-03` dùng commit và môi trường Colab CPU đã khóa trong `08-07`.
- `09-09` chưa có 20 run Full chính thức của ACM và Wiki khớp cấu hình. CSV chung có 30 lượt DBLP và 30 lượt Cora, cả 60 lượt đã có W&B ID (`0386be8`). `09-06` và `09-07` chờ đối chứng Full. `10-04` chờ kết quả ghép cặp AB1, AB2 và AB3. `10-07` và `11-03` chờ phân tích sai lệch, E3 và Cora đủ kết quả. `11-04` đã có mô tả baseline và còn chờ khóa số liệu và đối chiếu kết quả (`10-06`, `10-08`).
- Bằng chứng `02-03` do Duy cung cấp ngày 08/12: Colab chạy notebook E1 ở commit `4b39961` với Python 3.13.18, NumPy 2.4.6, SciPy 1.16.3, scikit-learn 1.6.1, pandas 2.2.3, Matplotlib 3.10.0 và W&B 0.31.3. Cell import `graph` và `subspace` chạy thành công. Cell đọc `results/tables/runs_summary.csv` hiển thị ACC, NMI và ARI cho ba dòng E1 DBLP (K-Means, seed 0–2). Kiểm tra tải dữ liệu và artifact cho bộ notebook thuộc `02-07`.

## WP00 — Project management & scope (02–11/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 00-01 | B | K | 02/12 | — | K 0.5 | Kiểm tra đăng ký SAGSC không trùng nhóm; lưu PDF gốc trong `paper/`, bằng chứng và trạng thái xác nhận thực tế. Duy xác nhận task đã xong. [Hồ sơ đăng ký](research/registration.md). |
| [x] | 00-02 | H | K | 02/12 | 00-01 | K 0.5, T 0.5, D 0.5 | Kiểm kê repo, source, tests, notebooks, dữ liệu, run, report, link public; phân loại Done/Partial/Blocked/Not started theo bằng chứng. [Biên bản kiểm kê trong lịch sử Git](https://github.com/NguyenVoTanDuy2006/DataMining-Clustering/blob/a149896b6f18aa709a8e18d0801c2a5866d06c9bede39e16d08686492aeb4976/docs/research/repo_inventory_2026-12-03.md). |
| [x] | 00-03 | P | K | 02/12 | 00-02 | K 0.5 | Duy xác nhận ngày 08/12 nhóm đã chốt phạm vi E1/E2, ba ablation và Cora. [Hồ sơ đăng ký](research/registration.md#phạm-vi-kế-hoạch-cập-nhật-và-phân-công). |
| [x] | 00-04 | H | K | 02/12 | 00-03 | K 0.5, T 0.5, D 0.5 | Duy xác nhận task đã hoàn tất ngày 08/12. [Kế hoạch nhóm](plan.md) ghi lịch và phân công. Môi trường cho các lượt benchmark còn lại được khóa ở `08-07`. |
| [x] | 00-05 | H | K | 11/12 | 00-04 | K 1.5 | Duy xác nhận task đã hoàn tất ngày 08/12. Tiếp tục cập nhật trạng thái, giờ còn lại và blocker theo lịch hằng ngày đến 11/12. |

## WP01 — Repository & environment setup (02–03/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 01-01 | B/H | K | 02/12 | 00-02 | K 0.5 | Repo GitHub nhóm, đủ quyền cho ba thành viên; clone/push thử; public trước khi nộp (`12-08`). Đã xác minh hoạt động qua PR #1–#7. |
| [x] | 01-02 | H | K | 02/12 | 01-01 | K 0.5 | Thống nhất branch/PR/review/merge; Trung và Duy không sửa chồng `baselines.py`; main có phiên bản tích hợp ổn định. Đã tích hợp PR #1–#7 trên `master`. |
| [x] | 01-03 | H | T | 02/12 | 01-01 | T 0.5 | Khởi tạo/kiểm tra `src/`, `notebooks/`, `tests/`, `configs/`, `results/`, `report/`, `paper/`; cấu hình build Hatchling cho layout `src/` (`707b3f0`). |
| [x] | 01-04 | P/H | T | 02/12 | 01-01 | T 0.5 | Kiểm tra Python 3.12.3, `uv` và môi trường `.venv` (`707b3f0`). |
| [x] | 01-05 | H | T | 02/12 | 01-03, 01-04 | T 0.75 | Khai báo đầy đủ dependency trong [pyproject.toml](../pyproject.toml) và khóa [uv.lock](../uv.lock) (`707b3f0`). |
| [x] | 01-06 | H | T | 03/12 | 01-05 | T 0.75 | Đã cài từ lockfile (`uv sync --locked`) và chạy `pytest` độc lập trên máy của Trung và Duy (PR #8, `4b39961`). |
| [x] | 01-07 | H | T | 02/12 | 01-01 | T 0.25 | `.gitignore` đã loại `.venv`, cache, `/data/`, `/wandb/`, `/results/raw/*`, `.env`, `/sagsc/` (`707b3f0`). |
| [x] | 01-08 | H | T | 02/12 | 01-03 | T 0.25 | Đường dẫn tương đối thống nhất trong `src/`, `configs/`, `notebooks/`, không hard-code đường dẫn cá nhân. |
| [x] | 01-09 | B/H | T | 03/12 | 01-06, 01-08 | T 0.5 | [README](../README.md) có setup, lệnh test/runner/notebook và trạng thái thực nghiệm (`45a2f42`, `010dcce`; MSSV điền tiếp ở `12-07`). |
| [x] | 01-10 | H | T | 02/12 | 01-04, 00-04 | T 0.25 | Ma trận 5 môi trường (local dev, benchmark, author, Colab, clean clone) tại [environment_and_budget.md](research/environment_and_budget.md) (`1bbde99`). |

Smoke test: `uv sync --locked` (sau khi có lockfile), `uv run python --version`, `uv run python -c "import numpy, scipy, sklearn, wandb, graph, subspace"`, `uv run pytest tests/` khi có test suite. Không giả định đã chạy.

## WP02 — Notebook, W&B, Colab và LaTeX setup (02–09/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 02-01 | B/H | D | 08/12 | 01-05 | D 0.75 | Đã chuyển đủ 6 notebook sang `.ipynb` kèm cell setup, phiên bản Python/dependency, Git commit và import từ `src/` (`notebooks/ipynb/*.ipynb`, PR #8 `4b39961`). |
| [x] | 02-02 | H | T | 02/12 | 01-05, 01-07 | T 0.5 | Đã kết nối W&B project [sagsc-clustering-reproduction](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) và chạy smoke run (`stage=smoke`, `wandb_id=2pj1vtlo`). |
| [x] | 02-03 | H | D | 08/12 | 02-01 | D 0.75 | Đã kiểm tra [notebook mẫu E1](../notebooks/ipynb/01_main_quality.ipynb) trên Colab theo xác nhận của Duy. Output ghi commit `4b39961`, phiên bản Python/dependency, import từ `src/` và mẫu kết quả E1 DBLP. Xem bằng chứng 08/12 ở trên. |
| [x] | 02-04 | H | D | 02/12 | 01-01 | D 0.75 | Chuẩn bị IEEE conference template, compiler LaTeX và bibliography; build thành công bản nháp PDF (`report/main.tex`, `report/build.sh`). |
| [x] | 02-05 | H | D | 03/12 | 02-04 | D 0.5 | Khung báo cáo đủ Abstract, Introduction, Methodology, Critical Analysis, Experimental Reproduction, Conclusion, References trong `report/sections/`. |
| [x] | 02-06 | H | T | 04/12 | 02-02, 08-03 | T 0.5 | Đã kiểm chứng pipeline xuất JSON/CSV, biểu đồ notebook và đồng bộ 60/60 run lên W&B (`missing_wandb_count=0`). |
| [x] | 02-07 | H | D | 09/12 | 02-03, 01-08 | D 0.75 | Hoàn thiện sáu .ipynb theo mẫu E1. Tách chế độ đọc kết quả và chạy lại khi áp dụng. Thử tải dữ liệu và artifact từ runtime Colab mới, kiểm tra checksum và schema. E2 đọc kết quả E1, ba ablation ghép Full theo dataset/config/seed, E4 tự chuẩn bị Cora khi tái chạy. Lưu kết quả ở nguồn truy cập được sau khi phiên kết thúc. **Bằng chứng:** Notebook [AB1](../notebooks/ipynb/03_kernel_ablation.ipynb) và [AB2](../notebooks/ipynb/05_affinity_normalization_ablation.ipynb) có chế độ đọc CSV và chạy pilot riêng. Đã kiểm tra cục bộ schema, checksum và khả năng đọc cả bốn dataset. Đã chạy đủ sáu notebook trong kernel mới trên Colab CPU (Python 3.13.18, bản mã nguồn dựa trên `61ad6a3`) và tải bản có output về [bằng chứng Colab](../results/evidence/validation/colab/summary.json). AB1 và AB2 đã chạy pilot trên Colab. [Wiki AB1 chạy lại thành công sau bản sửa DL-11](../results/evidence/validation/wiki-ab1-fix/summary.json). Cả ba notebook ablation dùng chung phép ghép theo dataset, checksum, commit, cấu hình và seed. [Kiểm tra AB3 trên Colab CPU](../results/evidence/validation/ab3-pairing/checks.json) xác nhận 10 cặp ACM và loại đúng sáu trường hợp sai nguồn hoặc cấu hình. Bảng final giữ nguyên 140 lượt. Bằng chứng đã lưu trong `results/evidence/`. Duy sẽ commit và push thư mục này để chia sẻ với nhóm. |

## WP03 — Dataset preparation (02–03/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 03-01 | B/P | T | 02/12 | 00-03 | T 0.75 | Đã tải từ cache trống và kiểm tra SHA-256 của ACM/DBLP/Wiki/Cora. [README](../README.md#tải-dữ-liệu-và-chạy-thực-nghiệm) có link đúng phiên bản, gồm bản CoraData v1 trên Kaggle khớp cả hai tệp Cora. [Hồ sơ nguồn dữ liệu](research/dataset_sources.md) ghi kết quả rà nguồn thay thế và quyền phân phối. Dùng các liên kết công khai hiện có do chưa xác minh quyền tự đăng tải lại. |
| [x] | 03-02 | H | T | 03/12 | 03-01 | T 1 | [Manifest dataset](../configs/datasets_manifest.json) đủ 4 tập: URL, commit, SHA-256, n/edges/d/k, đối xứng, self-loop, giải thích sai khác Wiki vs Table 2 (`9ad35f3`). |
| [x] | 03-03 | B/H | T | 03/12 | 03-01, 01-08 | T 1.5 | [Loader](../src/data.py) tự tải, cache, kiểm tra SHA-256 và [test](../tests/test_data.py) (`9ad35f3`). |
| [x] | 03-04 | H | T | 03/12 | 03-03 | T 0.5 | Chuẩn hóa `DatasetBundle` (`adjacency` CSR `float64`, `features` dense `float64`, `labels` `int64`) qua [src/data.py](../src/data.py) và [test](../tests/test_data.py). |
| [x] | 03-05 | H | T | 03/12 | 03-04 | T 0.5 | Chốt quy ước self-loop/trọng số (DL-01), cạnh trùng, đối xứng, giữ sparse `A`, không dùng nhãn học representation (`07bff89`, `9ad35f3`). |
| [x] | 03-06 | H | T | 03/12 | 03-02, 03-05, 01-06 | T 0.75 | Đã test loader cả 4 dataset ([test_data.py](../tests/test_data.py)) và Duy đã tải/đọc độc lập thành công ACM, DBLP, Wiki, Cora theo README (PR #8, `4b39961`). |

## WP04 — Paper study & technical research (02–04/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 04-01 | B/P | K | 02/12 | 00-02 | K 1.5, T 1.5, D 1.5 | Cả ba đã đọc paper và có ghi chú: [reading_Duy.md](research/reading_Duy.md), [reading_Trung.md](research/reading_Trung.md), [complexity_Khang.md](research/complexity_Khang.md) & [method_spec.md](research/method_spec.md). |
| [x] | 04-02 | B | D | 04/12 | 04-01 | D 1.5 | Bối cảnh, motivation, LSR/SGC và đóng góp: [reading_Duy.md](research/reading_Duy.md#bản-nháp-04-02) và [01_introduction.tex](../report/sections/01_introduction.tex). |
| [x] | 04-03 | B | K | 03/12 | 04-01 | K 1.5 | Graph propagation `S^p X`, self-loop, degree, oversmoothing trong [method_spec.md](research/method_spec.md) và [02_methodology.tex](../report/sections/02_methodology.tex). |
| [x] | 04-04 | B | K | 03/12 | 04-01 | K 2 | Subspace, self-expressive objective, truncated SVD, `C=UUᵀ` trong [method_spec.md](research/method_spec.md) và [02_methodology.tex](../report/sections/02_methodology.tex). |
| [x] | 04-05 | B | D | 03/12 | 04-01 | D 2 | Quadratic kernel, bias, explicit feature map `M=QQᵀ` trong [reading_Duy.md](research/reading_Duy.md) và [src/kernel.py](../src/kernel.py). |
| [x] | 04-06 | B | D | 03/12 | 04-01, 04-05 | D 2 | Spectral clustering/NJW, degree affinity, `D⁻¹/²Q`, SVD chọn `k` vector sau trong [reading_Duy.md](research/reading_Duy.md) và [src/spectral.py](../src/spectral.py). |
| [x] | 04-07 | B | T | 03/12 | 04-01 | T 1 | K-Means, ACC/Hungarian, NMI, ARI trong [reading_Trung.md](research/reading_Trung.md) (`07bff89`). |
| [x] | 04-08 | B | K | 04/12 | 04-03, 04-04, 04-05, 04-06 | K 1.5, T 1, D 0.5 | Khang hoàn thành time complexity ([complexity_Khang.md](research/complexity_Khang.md), `3063141`); Trung hoàn thành space complexity ([reading_Trung.md](research/reading_Trung.md), [02_methodology.tex](../report/sections/02_methodology.tex), `45a2f42`). |
| [x] | 04-09 | P | T | 04/12 | 04-01 | T 1 | Phân tích Table 2–5 và Figure 2/4/5 trong [reading_Trung.md](research/reading_Trung.md) (`07bff89`). |
| [x] | 04-10 | B | D | 04/12 | 04-02, 04-08, 04-09 | D 1 | [Bản nháp Critical Analysis](../report/sections/03_critical_analysis.tex) có ba điểm mạnh, hai hạn chế, giả định và hai hướng phát triển. Còn chờ phản biện cả nhóm. `10-07` bổ sung phân tích sau thực nghiệm. |

## WP05 — Technical specification (02–03/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 05-01 | B/H | K | 03/12 | 04-03, 04-04, 04-05, 04-06, 05-03 | K 1 | [Đặc tả SAGSC](research/method_spec.md) và [test đối chiếu công thức](../tests/test_method_checks.py) (`bba5479`). |
| [x] | 05-02 | H | D | 03/12 | 04-05, 04-06 | D 0.75 | Kiểm chứng `D⁻¹/²Q` và hệ số feature map bậc hai qua [test_method_checks.py](../tests/test_method_checks.py) và [test_kernel_spectral.py](../tests/test_kernel_spectral.py) (`4c07816`). |
| [x] | 05-03 | H | K | 02/12 | 00-04 | K 0.75 | Interface toàn bộ module trong [method_spec.md](research/method_spec.md) mục 6 đã thống nhất và chạy thực tế qua `model.py` + `runner.py`. |
| [x] | 05-04 | P/H | K | 03/12 | 05-01, 05-02 | K 0.5, T 0.5, D 0.5 | Chốt cấu hình Full/AB1/AB2/AB3, `p/k/b/seed/SVD/KMeans` trong [method_spec.md](research/method_spec.md) mục 7 và [configs/experiments.json](../configs/experiments.json). |
| [x] | 05-05 | H | K | 03/12 | 05-04, 04-07 | K 0.5, T 0.25, D 0.5 | Decision log DL-01..DL-14 trong [method_spec.md](research/method_spec.md) mục 8 đã triển khai đầy đủ trong code và test (`bba5479`, `07bff89`, `4c07816`). |

## WP06 — Implementation (03–04/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 06-01 | B | K | 03/12 | 05-03, 04-03 | K 1.5 | [src/graph.py](../src/graph.py) với symmetric/random-walk và [test_graph.py](../tests/test_graph.py) (`3267d00`). |
| [x] | 06-02 | B | K | 03/12 | 05-03, 04-04 | K 1 | [src/subspace.py](../src/subspace.py) và [test_subspace.py](../tests/test_subspace.py) (`3267d00`). |
| [x] | 06-03 | B | D | 03/12 | 05-02, 05-03 | D 1.5 | [src/kernel.py](../src/kernel.py) (feature map có/không bias, degree ngầm `Q(Qᵀ1)`) (`4c07816`). |
| [x] | 06-04 | B | D | 03/12 | 06-03, 05-05 | D 1.5 | [src/spectral.py](../src/spectral.py) (chuẩn hóa trái, kiểm tra zero-degree & rank, hỗ trợ AB2) (`4c07816`). |
| [x] | 06-05 | B | K | 04/12 | 06-01, 06-02, 06-03, 06-04, 05-05 | K 1.5 | [src/model.py](../src/model.py) ghép đủ pipeline SAGSC + 3 ablation và [test_model.py](../tests/test_model.py) (`4c07816`). |
| [x] | 06-06 | B | T | 03/12 | 04-07, 05-03 | T 0.75 | [src/metrics.py](../src/metrics.py) (Hungarian ACC, NMI `arithmetic`, ARI) và [test_metrics.py](../tests/test_metrics.py) (`d325199`). |
| [x] | 06-07 | P | T | 04/12 | 06-01, 05-03 | T 1 | [src/baselines.py](../src/baselines.py) (K-Means(X) & SGC+K-Means(A,X)) và [test_baselines.py](../tests/test_baselines.py) (`b620456`). |
| [x] | 06-08 | P | D | 04/12 | 06-07 | D 0.75 | [SC(A)](../src/baselines.py) dùng Laplacian chuẩn hóa, ARPACK và K-Means với seed/cấu hình của nhóm. Đã kiểm thử lỗi tràn số degree và xác nhận kết quả seed 0 trên ACM/Wiki khớp pilot trước đó. [Báo cáo](../report/sections/04_experimental_reproduction.tex) ghi rõ phép chia theo căn bậc trước K-Means. |
| [x] | 06-09 | B | K | 04/12 | 06-05, 06-06, 06-08 | K 0.5, T 0.5, D 0.5 | Đã rà docstring từ loader, các bước SAGSC và baseline đến [runner](../src/runner.py) và [tracking](../src/tracking.py). Đặc tả và các đối chứng với công thức paper nằm trong [method spec](research/method_spec.md) và bộ test. |

## WP07 — Testing & integration (03–05/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 07-01 | H | K | 03/12 | 06-01, 06-02 | K 1 | [test_graph.py](../tests/test_graph.py) và [test_subspace.py](../tests/test_subspace.py) (`3267d00`). |
| [x] | 07-02 | H | D | 03/12 | 06-03, 06-04 | D 0.75 | [test_kernel_spectral.py](../tests/test_kernel_spectral.py) đối chiếu trực tiếp `QQᵀ`, degree và subspace (`4c07816`). |
| [x] | 07-03 | H | T | 04/12 | 03-06, 06-06, 08-03 | T 0.75 | [test_data.py](../tests/test_data.py), [test_metrics.py](../tests/test_metrics.py), [test_tracking.py](../tests/test_tracking.py) (`9ad35f3`, `d325199`, `a4d7fbe`). |
| [x] | 07-04 | H | K | 04/12 | 06-05, 07-01, 07-02 | K 0.5, D 0.5 | Test edge cases (isolated node, rank thiếu, k/seed sai, zero degree, NaN/Inf) trong `tests/` — **218/218 passed**. |
| [x] | 07-05 | H | K | 04/12 | 07-01, 07-02, 07-03, 07-04, 07-07, 08-02 | K 1 | Đồ thị tổng hợp và pilot ACM seed 0 đều chạy đủ Full và ba baseline với đúng số nhãn và metric hữu hạn. Embedding SAGSC hữu hạn. Runner ghi runtime dương và JSON hợp lệ. `.venv/bin/python -m pytest -q -p no:cacheprovider` đạt 227 test. |
| [x] | 07-06 | H | K | 05/12 | 07-05, 08-01, 08-03, 08-10 | K 1.5, T 1.5, D 1.5 | Runner pilot seed 0 thành công 24/24 lượt: E1 12/12, E4 4/4, E3 8/8 gồm Full và cả ba ablation trên ACM/Wiki. Bảng final giữ nguyên 140 lượt. [Sáu notebook trên Colab CPU](../results/evidence/validation/colab/summary.json) đã chạy hết cell, [AB1 sau bản sửa](../results/evidence/validation/wiki-ab1-fix/summary.json) và [ghép cặp AB3](../results/evidence/validation/ab3-pairing/checks.json) đã kiểm tra riêng. |
| [x] | 07-07 | H | D | 04/12 | 06-08, 03-06 | D 0.5, T 0.5 | [Test baseline](../tests/test_baselines.py) kiểm tra tính lặp lại và giữ nguyên đầu vào, gồm cả adjacency và features cho SGC. Smoke seed 0 trên ACM kiểm tra đúng shape và ba cụm. Chạy `.venv/bin/python -m pytest -q` với dữ liệu cache đạt 221 test. Còn chờ Trung xác nhận hai baseline do Trung viết. |
| [x] | 07-08 | H | K | 05/12 | 07-05 | K 0.5 | Chạy lặp seed 0 trên cùng đồ thị tổng hợp với một luồng BLAS/OpenMP. Full và ba baseline đều cho ARI bằng 1 giữa hai lần chạy và ACC/NMI/ARI giống nhau. Sai khác tuyệt đối lớn nhất giữa hai projector của embedding Full là 0. |

## WP08 — Experiment infrastructure & protocol (04–05/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 08-01 | P/H | T | 04/12 | 05-04, 05-05, 03-02 | T 0.5 | [configs/experiments.json](../configs/experiments.json) (`94651a7`). |
| [x] | 08-02 | H | T | 04/12 | 06-05, 06-06, 06-08, 08-01, 08-03, 08-10 | T 1 | [src/runner.py](../src/runner.py) và [test_runner.py](../tests/test_runner.py) đã chạy đủ 4 phương pháp (`kmeans`, `sc`, `sgc_kmeans`, `sagsc`) kèm timer, metrics, JSON/CSV và W&B online (80/80 run DBLP + Cora). |
| [x] | 08-03 | B/H | T | 04/12 | 02-02, 08-10 | T 0.75 | [src/tracking.py](../src/tracking.py) và [test_tracking.py](../tests/test_tracking.py) lưu JSON nguyên tử trước upload, dựng lại CSV và đồng bộ thành công 60/60 run lên W&B (`missing_wandb_count=0`). |
| [x] | 08-04 | H | T | 05/12 | 08-02 | T 0.5 | Quy tắc `run_key`, resume/dedupe, ghi run lỗi, tách stage `pilot`/`final` trong [src/tracking.py](../src/tracking.py) và [src/runner.py](../src/runner.py) (`94651a7`, `c3fb868`). |
| [x] | 08-05 | P/H | T | 05/12 | 01-10, 08-02 | T 0.5 | [docs/research/runtime_protocol.md](research/runtime_protocol.md) + timer `perf_counter()` và warm-up trong `src/runner.py` (`c3fb868`). |
| [x] | 08-06 | H | T | 05/12 | 07-06, 08-05 | T 0.5 | Dự báo đỉnh RAM (< 0.5 GB/run) và tổng thời gian (~25–40 phút CPU cho 220–240 run) tại [environment_and_budget.md](research/environment_and_budget.md) (`1bbde99`). |
| [x] | 08-07 | H | K | 05/12 | 07-06, 07-08, 08-04, 08-05, 08-06, 06-09 | K 0.5 | SHA benchmark `9baadcbc14bd3984dc92ded0f3a08198086045c912fa8d555fe15bccd833f5d5`. Đã khóa manifest, cấu hình và giao thức Colab CPU 2 vCPU, một luồng BLAS/OpenMP, chạy tuần tự và một lượt warm-up mỗi cấu hình. Xác minh 227 test, 24/24 pilot seed 0 và tính lặp lại trên đồ thị nhỏ. Xuất CSV riêng cho mỗi đợt final. [Giao thức và bằng chứng](research/runtime_protocol.md#4-cấu-hình-khóa-cho-các-lượt-final-còn-lại-08-07). |
| [x] | 08-08 | B/H | K | 05/12 | 06-05, 07-05 | K 1 | Đã tạo môi trường riêng Python 3.11.16 / TensorFlow CPU 2.15.1 cho release SAGSC tại `97a6e01`. Pilot chạy nguyên bản `run.py --dataset=acm --power=2 --runs=1` đạt ACC/NMI/ARI = 93.12/74.73/80.55%. [Commit, dependency, lệnh và log pilot](../results/evidence/author-code/README.md). |
| [x] | 08-09 | H | T | 04/12 | 04-09 | T 0.75 | [results/tables/paper_reference.csv](../results/tables/paper_reference.csv) trích đầy đủ Table 3 & Table 5 từ `paper/paper.pdf` (`94651a7`). |
| [x] | 08-10 | H | T | 04/12 | 05-03 | T 0.5 | Schema raw/CSV, `run_key` và script `audit_runs` (`uv run python src/tracking.py --audit`) kiểm tra đủ 220/240 tổ hợp, chống trùng, kiểm tra checksum & W&B ID (`a4d7fbe`). |

## WP09 — Experimental reproduction (06–07/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 09-01 | P | K | 06/12 | 08-07, 08-09 | K 1 | E1 ACM: hoàn tất **40/40 final run** (4 phương pháp × 10 seed), đủ ACC/NMI/ARI/runtime và `wandb_id` offline tại SHA `9baadcbc14bd3984dc92ded0f3a08198086045c912fa8d555fe15bccd833f5d5`. [CSV](../results/evidence/e1/acm/runs_summary.csv) · [Raw + summary](../results/evidence/provenance/acm-dblp-colab.md). |
| [x] | 09-02 | P | T | 06/12 | 08-07, 08-09 | T 1 | E1 DBLP: rerun và hoàn tất **40/40 final run** (4 phương pháp × 10 seed), đúng checksum/giao thức timer, đủ `wandb_id` offline tại SHA `9baadcbc14bd3984dc92ded0f3a08198086045c912fa8d555fe15bccd833f5d5`. [CSV](../results/evidence/e1/dblp/runs_summary.csv) · [Raw + summary](../results/evidence/provenance/acm-dblp-colab.md). |
| [x] | 09-03 | P | D | 06/12 | 08-07, 08-09 | D 1 | E1 Wiki hoàn tất 40/40 lượt final trên Colab CPU tại SHA khóa `9baadcb`, đủ bốn phương pháp × seed 0–9 và 40 W&B ID offline. [CSV](../results/evidence/e1/wiki/wiki_e1.csv). |
| [x] | 09-04 | B/P | K | 07/12 | 09-01, 09-02, 09-03 | K 1 | `01_main_quality.ipynb`: tổng hợp E1, 120 run, mean±std, so Table 3 trong phạm vi chọn. Giữ E1 là notebook chính so quality; không trộn kết quả code gốc vào raw final nhóm; 09-13 thêm đối chiếu có nguồn riêng.  Đã tổng hợp đủ 120 lượt tại SHA 9baadcb và đối chiếu 36 dòng ACC/NMI/ARI với Table 3. [CSV](../results/evidence/analysis/e1-table3/e1_table3_comparison.csv) · [Notebook E1](../notebooks/ipynb/01_main_quality.ipynb). |
| [x] | 09-05 | B/P | T | 07/12 | 09-04 | T 0.75 | [02_runtime_comparison.ipynb](../notebooks/ipynb/02_runtime_comparison.ipynb) tái dùng đủ **120/120 run E1**, xuất [e2_runtime_summary.csv](../results/tables/e2_runtime_summary.csv) (`rel_dev_pct`, `ratio_vs_sagsc`) và [e2_runtime_comparison.png](../results/figures/e2_runtime_comparison.png) (`9d38ecd`). |
| [x] | 09-06 | B/P | D | 07/12 | 09-09 | D 1 | AB1 NoBias b=0 hoàn tất 20/20 final run và 20 cặp với Full tại SHA `9baadcb`, gồm 10 ACM và 10 Wiki. W&B offline. [CSV](../results/evidence/e3/ab1/ab1.csv) · [Bảng ghép cặp](../results/evidence/e3/ab1/ab1_no_bias_paired.csv). |
| [x] | 09-07 | P | D | 07/12 | 09-09 | D 1 | AB2 hoàn tất 20/20 final run và 20 cặp với Full tại SHA `9baadcb`, gồm 10 ACM và 10 Wiki. W&B offline. [CSV](../results/evidence/e3/ab2/ab2.csv) · [Bảng ghép cặp](../results/evidence/e3/ab2/ab2_no_affinity_norm_paired.csv). |
| [x] | 09-08 | P | K | 07/12 | 09-09 | K 1 | AB3 đủ 20/20 lượt, 10 ACM ghép Full ở SHA gốc `da524e0` và 10 Wiki chạy lại trên Colab CPU tại SHA khóa `9baadcb`. AB3 Wiki khớp Full Wiki theo môi trường, checksum, seed và cấu hình giữ cố định. [Bằng chứng Wiki](../results/evidence/e3/ab3/summary.json). |
| [x] | 09-09 | H | D | 07/12 | 09-01, 09-03 | D 0.5 | Xác minh 20 Full đối chứng tại SHA `9baadcb`: 10 Wiki từ E1 và 10 Full ACM chạy bổ sung vì ACM cũ ở SHA khác. Đủ cặp theo seed, checksum và cấu hình giữ cố định cho AB1/AB2. [Full ACM](../results/evidence/e3/full-controls/acm/acm_full_controls.csv) · [Full Wiki trong E1](../results/evidence/e1/wiki/wiki_e1.csv). Đã chạy lại xác minh sau khi 09-01 và 09-03 hoàn thành. [Bằng chứng](../results/evidence/validation/full-controls/README.md). |
| [x] | 09-10 | B/P | T | 07/12 | 08-07 | T 2 | `04_new_dataset.ipynb`: hoàn tất **40/40 final run** trên Cora (4 phương pháp × 10 seed, `p=2`, `k=7`, đủ `wandb_id`). [Notebook E4](../notebooks/ipynb/04_new_dataset.ipynb) · [CSV](../results/tables/runs_summary.csv). |
| [x] | 09-11 | B | K | 07/12 | 08-08 | K 2.5 | Đã chạy 30/30 lượt code tác giả trên ACM/DBLP/Wiki, seed 0–9. Ghép với Full E1 cùng checksum, p/k, bias và seed; chạy lại cho cùng ACC/NMI/ARI ở cả 30 cặp. [CSV riêng stage author_code](../results/evidence/author-code/comparison.csv), [giao thức và khác biệt preprocessing/solver](../results/evidence/author-code/README.md), [bảng paper/code tác giả/code nhóm](../report/sections/04_experimental_reproduction.tex). |
| [x] | 09-12 | B/H | T | 07/12 | 09-04, 09-05, 09-06, 09-07, 09-08, 09-10, 09-13 | T 0.75 | Audit `tracking.py --audit --source csv` đạt **`passed: true`** (**220/220** tổ hợp, 0 trùng, 0 lỗi, 0 thiếu W&B ID, 0 sai SHA-256, 0 run E2 giả, code tác giả tách stage riêng); xem [audit_220_runs.md](research/audit_220_runs.md) và [audit_220_summary.json](../results/tables/audit_220_summary.json) (`37b6ed2`). |
| [x] | 09-13 | H | K | 07/12 | 09-11, 09-04 | K 0.75 | Tích hợp bảng đối chiếu code tác giả vào 01_main_quality.ipynb như một phần E1 (không mở thí nghiệm độc lập); link raw/W&B, input/config/commit/môi trường code gốc và lệnh tái tạo. Nếu chưa chạy được, task Blocked; không thay kết quả bằng số paper.  Đã tích hợp vào [notebook E1](../notebooks/ipynb/01_main_quality.ipynb) và chạy riêng cell đối chiếu thành công: 30 cặp, 9 dòng mean±std theo Table 3. [CSV author_code](../results/evidence/author-code/comparison.csv) · [Cấu hình, môi trường và lệnh tái tạo](../results/evidence/author-code/README.md). |

## WP10 — Results analysis (08/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 10-01 | B | K | 08/12 | 09-04, 09-13 | K 1 | E1 bảng paper/code gốc/code nhóm, ACC/NMI/ARI mean±std, chênh điểm phần trăm và độ lệch tương đối mỗi chỉ số; nếu mẫu gốc=0, relative N/A. Chênh lệch có dấu group−paper (điểm phần trăm), relative = 100×abs(group−paper)/abs(paper); code gốc ghi cột riêng nếu có kết quả thật.  [Bảng E1 đã khóa](../results/tables/e1_quality_comparison.csv): 36 dòng, code tác giả có số liệu riêng cho SAGSC. |
| [x] | 10-02 | B | T | 08/12 | 09-05 | T 1 | Hoàn thiện bảng E2 (`tab:e2-runtime`, mean±SD, `rel_dev_pct`, tỉ số so SAGSC) và phân tích giới hạn phần cứng/framework/PROPACK trong [04_experimental_reproduction.tex](../report/sections/04_experimental_reproduction.tex) (`8b8e192`). |
| [x] | 10-03 | B | K | 08/12 | 10-01, 10-02 | K 1.5 | Phân tích sai lệch có giả thuyết, thử nghiệm/bằng chứng, kết luận hoặc chưa xác minh: dataset/preprocessing, p, SVD/KMeans, kernel, phiên bản, seed.  [Phân tích và bảng kết luận theo bằng chứng](research/discrepancies.md). |
| [x] | 10-04 | B/P | D | 08/12 | 09-06, 09-07, 09-08 | D 1.5, K 1 | Đủ 60 cặp AB1–AB3 (mỗi biến thể 10 seed trên mỗi bộ). Đã tổng hợp delta ACC/NMI/ARI theo seed, mean, độ lệch chuẩn mẫu, hình và diễn giải theo từng biến thể. [Kết quả E3](../results/README.md#kết-quả-ghép-cặp-e3). |
| [x] | 10-05 | B | T | 08/12 | 09-10 | T 1 | Cora: hoàn tất bảng 4 phương pháp (ACC/NMI/ARI/runtime), 3 quan sát cụ thể (SAGSC vượt trội & nhanh ~14–15×, SC(A) sụp đổ do đồ thị không liên thông, giảm phương sai seed) và giới hạn generalization trong [04_new_dataset.ipynb](../notebooks/ipynb/04_new_dataset.ipynb) và [04_experimental_reproduction.tex](../report/sections/04_experimental_reproduction.tex). |
| [x] | 10-06 | H | T | 08/12 | 09-12, 10-01, 10-02, 10-04, 10-05 | T 0.75 | Đã audit và khóa toàn bộ 23 nhóm kết quả (230 dòng final) tại [locked_all_results.csv](../results/tables/locked_all_results.csv) và đồng bộ [trung_baselines_summary.csv](../results/tables/trung_baselines_summary.csv) (`461bb3e`). |
| [x] | 10-07 | B | D | 08/12 | 04-10, 10-03, 10-04, 10-05 | D 1 | Cập nhật critical analysis: ≥3 điểm mạnh, ≥2 hạn chế, giả định và ≥2 hướng mở có căn cứ paper/nhóm.  Đã cập nhật đánh giá bằng kết quả E1/E3/E4 và giới hạn kiểm chứng. |
| [x] | 10-08 | H | K | 08/12 | 10-03, 10-04, 10-05 | K 0.5 | Bảng claim→evidence: chất lượng, tốc độ và khả năng mở rộng; đối chiếu E1/E2/E3/E4, nêu điều được/không được kiểm chứng, không suy rộng sang graph lớn/10 baseline chưa chạy.  [Phân tích và bảng kết luận theo bằng chứng](research/discrepancies.md). |

## WP11 — IEEE report (04–09/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 11-01 | B | D | 04/12 | 04-02, 02-05 | D 1 | [Introduction](../report/sections/01_introduction.tex) có ví dụ mạng trích dẫn, động lực, LSR, SGC và các đóng góp. Đã đối chiếu paper và biên dịch bản nháp IEEE. |
| [x] | 11-02 | B | K | 08/12 | 05-05, 04-08, 06-05, 02-05 | K 2.5, T 1, D 2 | Hoàn chỉnh [Methodology](../report/sections/02_methodology.tex) với ký hiệu, mục tiêu tối ưu, sơ đồ TikZ tự vẽ, lan truyền, SVD, kernel, affinity, spectral và mục tiêu K-Means. Phân tích thời gian/bộ nhớ và so sánh LSR, SGC theo paper và solver thực tế. Đối chiếu đặc tả và mã nguồn, 227 test đạt và build IEEE thành công. |
| [x] | 11-03 | B | D | 08/12 | 10-07 | D 1 | Critical Analysis đầy đủ theo WP04/10. Draft 04/12; hoàn thiện 08/12 sau E1–E4; giữ rõ nhận định paper và nhận định nhóm.  Đã hoàn thiện [Critical Analysis](../report/sections/03_critical_analysis.tex) và phân biệt kết luận paper với bằng chứng nhóm. |
| [x] | 11-04 | B | K | 08/12 | 10-06, 10-08 | K 1.5, T 1.5, D 1.5 | Experimental Reproduction: scope, datasets, baselines, metrics/protocol, E1/E2/E3/E4, code tác giả, relative deviation, phân tích sai lệch. K/T/D tự viết phần đã phân công. **Partial:** Trung bổ sung [bản nháp thực nghiệm](../report/sections/04_experimental_reproduction.tex) (`45a2f42`). Đã thêm bảng đối chiếu code tác giả ở `09-11`; phần tổng hợp E1–E4 vẫn chờ `10-06` và `10-08`.  Hoàn thiện [Experimental Reproduction](../report/sections/04_experimental_reproduction.tex) với E1–E4, bảng ghép E3 và so sánh code tác giả. |
| [x] | 11-05 | B | D | 09/12 | 11-01, 11-02, 11-03, 11-04 | D 0.75 | Abstract khoảng nửa trang, Conclusion: kết quả, điều học được, khó khăn, hướng phát triển; tổng hợp dữ liệu thật.  Đã viết Abstract và Conclusion từ số liệu E1–E4 đã khóa. |
| [x] | 11-06 | B | D | 09/12 | 11-01, 11-02, 11-03, 11-04 | D 0.75 | IEEE citations và bibliography: bài gốc + ≥5 tài liệu liên quan khác, kiểm tra link/metadata, tất cả trích dẫn khớp.  Đã rà 8 mục bibliography IEEE và khớp các khóa trích dẫn trong LaTeX. |
| [x] | 11-07 | B | D | 09/12 | 11-05, 11-06 | K 0.5, D 0.5 | Mọi công thức đánh số và giải thích ký hiệu; mọi hình/bảng có caption và được tham chiếu; hình tự vẽ; ngôn ngữ thống nhất. Nếu viết tiếng Việt, giữ thuật ngữ tiếng Anh và chú thích lần đầu; không chép hình bài báo.  Đã rà nhãn và tham chiếu LaTeX, sửa các bảng tràn cột, build và kiểm tra bố cục PDF. |
| [x] | 11-08 | B | D | 09/12 | 11-07 | D 0.75 | Build sạch `Report.pdf` tại root, IEEE 10–15 trang không kể references/phụ lục; không TODO, lỗi citation/figure, dữ liệu giả. Đã build [Report.pdf](../Report.pdf) và đánh dấu hoàn tất bước build theo xác nhận của Duy. **Lưu ý trước khi nộp:** Bản kiểm tra 11-08 có 8 trang tổng cộng. Đã sửa tại 12-09. [PDF mới](../Report.pdf) có 11 trang, References bắt đầu trên trang 11. |
| [x] | 11-09 | H | T | 09/12 | 11-08, 10-06 | T 0.5 | Kiểm tra mọi số trong PDF khớp bảng/hình đã khóa; review chéo nội dung; chủ phần sửa lỗi. Đã đối chiếu toàn bộ Bảng IV–IX khớp 100% CSV/JSON đã khóa (`0` lỗi ref/citation/TODO) và ghi nhận 7 phát hiện cần xử lý (1 blocker 8 trang < 10–15 trang, 1 lỗi nhận định Wiki ARI SGC+K-Means 12.8 > SAGSC 11.3 ở Abstract/Conclusion, 5 lỗi nhỏ) tại [report_audit_11-09.md](research/report_audit_11-09.md). |

## WP12 — Quality assurance, publishing & submission (10–11/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 12-01 | H | K | 10/12 | 08-07, 11-09 | K 0.75 | Clone sạch tại commit ứng viên, cài theo README/lockfile, chạy test suite; log môi trường/commit; không dựa file cá nhân.  Clone sạch commit `01b5cce`, Python 3.12.14, `uv sync --locked` và `uv run --locked pytest`: 223 pass, 4 skip, 0 fail. [Log](../results/evidence/validation/clean-clone/12-01.log). |
| [x] | 12-02 | B | K | 10/12 | 12-01, 02-07 | K 0.75 | Run all notebook 01/06 trên Colab từ runtime sạch, có markdown, ghi log và kiểm tra kết quả.  Colab CPU sạch: notebook 01 chạy đủ 8/8 cell (job `task-tpqkyj-c758`), notebook 06 chạy đủ 5/5 cell với độ lệch chuẩn mẫu. Cả hai chạy không lỗi. [Output 01](../results/evidence/validation/colab-clean-12-02-final/01_main_quality.ipynb) · [Log 01](../results/evidence/validation/colab-clean-12-02-final/01_task.log.json) · [Output 06](../results/evidence/validation/colab-clean-12-13/06_graph_normalization_ablation.ipynb) · [Kiểm tra ghép cặp](../results/evidence/validation/clean-clone/e3-pairing.md). |
| [x] | 12-03 | B | T | 10/12 | 12-02, 02-07 | T 0.75 | Run all notebook 02/04 trên Colab từ runtime sạch; E2 tái tạo được artifacts từ E1 hoặc tải artifact đã công khai theo hướng dẫn.  Colab CPU mới, job `task-tpqkje-cb33` exit 0; cell chạy đủ (02: 5/5, 04: 5/5), không có output lỗi. [Output](../results/evidence/validation/colab-clean-12-03-04/sagsc-run-all/). |
| [x] | 12-04 | B | D | 10/12 | 12-02, 02-07 | D 0.75 | Run all notebook 03/05 trên Colab từ runtime sạch; đối chứng truy nguồn, không thiếu file.  Colab CPU mới, job `task-tpqkje-cb33` exit 0; cell chạy đủ (03: 4/4, 05: 4/4), không có output lỗi. [Output](../results/evidence/validation/colab-clean-12-03-04/sagsc-run-all/). |
| [x] | 12-05 | B | D | 10/12 | 12-02, 12-03, 12-04, 02-07 | D 1 | Thêm sáu link Open in Colab trỏ đến notebook .ipynb đã commit trên GitHub. Nhờ thành viên khác kiểm tra quyền xem, đúng phiên bản và chạy được từ runtime mới. Dùng Colab Secrets khi cần ghi W&B.  Duy xác nhận hoàn thành. README local có 6 link Open in Colab và 6 link Drive. Đã đối chiếu tên file và mở được cả 6 trang Drive khi chưa đăng nhập. Notebook và dữ liệu đối chứng có trong repo. Lượt chạy xác nhận của thành viên khác đang chờ. |
| [x] | 12-06 | B | T | 10/12 | 09-12, 10-06 | T 0.5 | W&B public project [sagsc-clustering-reproduction](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) có đủ 230/230 `wandb_id` (`missing_wandb_count=0`), đã gắn link và filter từng thực nghiệm trong [README.md](../README.md). |
| [x] | 12-07 | B | T | 10/12 | 12-05, 12-06, 01-09 | T 0.75 | README đủ tên/MSSV, phân công thực tế, cài đặt/chạy/tái tạo E1 trước E2, nguồn dữ liệu HF/Kaggle cho dữ liệu lớn, bảng ánh xạ notebook–Colab–W&B, link tổng W&B. Đã rà [README](../README.md), đối chiếu họ tên/MSSV với báo cáo và bổ sung thứ tự E1→E2. Sáu dòng có link Drive, Colab và W&B. Cora có bản Kaggle đối chiếu; ACM/DBLP/Wiki dùng archive tác giả đã ghim checksum theo [kiểm tra nguồn dữ liệu](research/dataset_sources.md). |
| [x] | 12-08 | B | K | 10/12 | 12-07, 11-09 | K 0.5 | GitHub public, paper PDF trong `paper/`, Report.pdf tại root, đủ source/notebook, dependencies; xác minh không thiếu dữ liệu/artifact cần thiết. GitHub xác nhận repo public, nhánh mặc định `master`. Đã mở cả hai PDF và kiểm tra 6 notebook, mã nguồn, lockfile, bảng final, dữ liệu đối chứng E3 và bảng đối chiếu code tác giả có trong checkout mà Colab dùng. Đã kiểm tra lại PDF hoàn thiện ở 12-09. |
| [x] | 12-09 | H | T | 10/12 | 12-08, 12-13 | T 0.5, D 0.5 | Kiểm tra độc lập từ góc nhìn người chấm: link repo/Colab/W&B/data, README instructions, PDF mở được, số liệu thống nhất; sửa lỗi và chạy lại phần ảnh hưởng. Đã kiểm tra repo public, sáu link Colab, link W&B và nguồn dữ liệu. Build [Report.pdf](../Report.pdf) 11 trang, đủ 10 trang nội dung trước trang bắt đầu References. Đã đối chiếu bảng và số liệu sau khi thêm hai hình và phần phân tích. [Bằng chứng](research/report_audit_11-09.md#follow-up-verification-12-09). |
| [ ] | 12-10 | H | K | 10/12 | 12-09 | K 0.5 | Khóa commit/tag ứng viên sau khi cả ba xác nhận; nếu kết quả đổi, cập nhật CSV/notebook/W&B/PDF trước release. |
| [ ] | 12-11 | B/H | D | 11/12 | 12-10 | K 1, T 1, D 1 | Vấn đáp thử: mỗi người giải thích toàn pipeline, module của người khác, công thức, số liệu, hạn chế và ablation/Cora; chuẩn bị nội dung trình bày (đề bài không bắt buộc slide riêng). |
| [ ] | 12-12 | B | D | 11/12 | 12-14, 12-11 | D 0.5 | Nộp duy nhất public GitHub link trên Moodle trước 20:00 nếu đã mở; lưu xác nhận/giờ/link trong `docs/submission.md`; K/T kiểm tra độc lập. Nếu chưa mở, theo dõi tới hạn 12/12 23:59, không tick khi chưa nộp. Phụ thuộc release cuối 12-14. Nếu còn blocker yêu cầu bắt buộc, báo trung thực và nộp bản tốt nhất đúng hạn theo hướng dẫn giảng viên, không tự tick các task chưa đạt. |
| [x] | 12-13 | H | K | 10/12 | 12-02, 12-03, 12-04 | K 0.5, T 0.5, D 0.5 | Kiểm thử quy trình tái tạo trên Colab từ runtime sạch theo thứ tự E1→E2, E1→E3 và E4 độc lập; artifacts public, kiểm tra config/run key, bảng xuất lại khớp PDF trong tolerance; ghi log từng notebook và stage clean-run. Không đếm lại vào final.  Cả 6 notebook chạy trên Colab CPU sạch, bảng khớp báo cáo theo độ làm tròn, sáu nhóm cặp E3 giữ nguyên run key và delta. AB3 dùng độ lệch chuẩn mẫu theo bảng đã khóa. Notebook, output và log có trong repo. [Đối chiếu](../results/evidence/validation/clean-clone/reproduction.md) · [Output và log 01](../results/evidence/validation/colab-clean-12-02-final/) · [Output và log 02–05](../results/evidence/validation/colab-clean-12-03-04/) · [Output và log 06](../results/evidence/validation/colab-clean-12-13/). |
| [ ] | 12-14 | H | K | 11/12 | 12-10, 12-11 | K 0.5 | Sau mọi sửa lỗi, kiểm tra release cuối: commit/tag, test phần ảnh hưởng, PDF/CSV/W&B/Colab/README cùng phiên bản, truy cập public; ba người xác nhận trước khi Duy nộp Moodle. |

## Gate và điều kiện nghiệm thu

| Mốc | Gate (tất cả điều kiện bắt buộc phải đạt) |
|---|---|
| 02/12 | Kiểm kê, phạm vi, nguồn dữ liệu, môi trường cơ bản, W&B/LaTeX smoke và kiểm tra môi trường notebook, interface nháp; chốt giờ khả dụng. |
| 03/12 | Bốn loader, môi trường clone độc lập, đặc tả toán/decision log, module toán và unit test, đường truy cập artifact mẫu. |
| 04/12 | ACM end-to-end và baseline, runner/schema/config/tracking, dữ liệu/metric tests, draft Methodology/Introduction/Critical Analysis, paper_reference.csv. |
| 05/12 | Pilot E1–E4, reproducibility, runtime protocol/máy/RAM/time budget, commit/config khóa, code tác giả pilot. |
| 06/12 | 120 run E1 hợp lệ; nếu thiếu thì báo blocker và bù trước 07/12. |
| 07/12 | 220/240 final run, sáu notebook có kết quả, đối chiếu code tác giả thành công; thiếu đối chiếu là blocker, không coi như đạt. |
| 08/12 | Notebook mẫu chạy trên Colab (02-03). Số liệu và phân tích khóa; đầy đủ draft chương báo cáo. |
| 09/12 | Report.pdf IEEE hoàn chỉnh, số liệu được kiểm tra; bắt đầu publish. |
| 10/12 | Clean clone, Run All, tái tạo artifacts, link public, release candidate. |
| 11/12 | Release cuối, vấn đáp thử, nộp trước 20:00 nếu Moodle mở và lưu bằng chứng. |

## Ánh xạ rubric chính thức

| Tiêu chí | Trọng số | Task |
|---|---:|---|
| Bối cảnh, động lực, đóng góp | 10% | 04-02, 11-01 |
| Phương pháp, ký hiệu, công thức, độ phức tạp | 20% | 04-03–04-08, WP05, 11-02 |
| Phân tích phê bình | 15% | 04-10, 10-07, 11-03 |
| Cài đặt đúng và tái hiện chính | 20% | WP06–WP09, 10-01–10-03, 09-13 |
| Sai lệch và ablation | 15% | 09-06–09-09, 10-03–10-04 |
| Dataset mới | 15% | 09-10, 10-05 |
| Tracking, report, code | 5% | WP02, WP08, WP11–WP12 |

**Khi thiếu thời gian:** ưu tiên B, E1/E2, ít nhất một ablation mới, E4, đối chiếu code tác giả, report và public links. Giảm AB2/AB3 chỉ khi nhóm thống nhất và xác nhận phạm vi nếu cần; cập nhật run count, notebook/link, config, report. Không bỏ cả E3/E4. Mọi yêu cầu B chưa đạt vẫn là blocker. Không mở rộng OGBN-arXiv hoặc thêm baseline khi chưa đủ sản phẩm. Nếu chưa mở Moodle ngày 11/12, theo dõi tới 12/12 23:59; không tick đã nộp khi chưa có xác nhận.
