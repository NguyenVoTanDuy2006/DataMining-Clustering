# SAGSC — Master Checklist triển khai và nghiệm thu

**Thời gian:** 02–11/12/2026 · Hạn chính thức: 12/12/2026, 23:59 (VN)  
**Nhóm:** Khang (K/TV1), Trung (T/TV2), Duy (D/TV3).  
**Cơ sở:** `requirement.md` (đề bài), `paper.pdf` (SAGSC, AAAI 2023), `plan.md` (kế hoạch lịch hiện hành).

Phiên bản đồng bộ v2: checklist là nguồn chính về ID, owner, deadline, dependency và Done; kế hoạch dùng cùng ID và mốc. Bộ tài liệu này là lịch hiện hành cho giai đoạn 02–11/12. Tiến độ Trung và Khang được đối chiếu ngày 08/12 với các sản phẩm đã merge trên `master` tại `e191feb`. Ngày 02/12 kiểm kê và bỏ qua công việc đã có bằng chứng đạt. Nếu sản phẩm hiện tại dùng quy ước khác nhưng đáp ứng mục đích, không tạo lại vô ích.

## Cách sử dụng

Tổng số task: **114**, 13 Work Packages. Giờ công theo người: K 43.5h, T 40.25h, D 40.75h; tổng 124.5h (chưa tính máy chạy).

- **B**: yêu cầu trực tiếp của đề bài; **P**: phạm vi/thiết lập theo plan nhóm; **H**: công việc hỗ trợ hoặc đề xuất để bảo đảm triển khai được. Có thể gộp các task H khi cùng sản phẩm, không bắt buộc tạo một file/issue cho mỗi hàng. Không bỏ yêu cầu B.
- Trạng thái `Not started / Partial / Blocked / Done`; ô chỉ tick khi đạt điều kiện. Mỗi issue (có thể gộp) ghi ID liên quan, owner, reviewer, deadline, dependency, trạng thái, bằng chứng (commit, log, notebook, W&B run ID, PDF...). Reviewer mặc định: T review K, D review T, K review D. Cả ba review các quyết định chung.
- Hạn là mốc đề xuất theo kế hoạch 10 ngày, không phải cam kết đã được xác nhận. Các task setup được ưu tiên ngày 02–03/12, pilot/kiểm tra dịch vụ ngày 05/12, không đợi đến nghiệm thu cuối. Giờ công v2 được tính từ từng task, là ước lượng sơ bộ khi còn phải làm, gồm cả phần chuẩn bị/viết nháp nhưng chưa gồm thời gian máy tự chạy. Kiểm kê 02/12 để xác nhận khả dụng; không coi giờ công là cam kết.
- **Phạm vi giữ nguyên:** E1 120 run (ACM/DBLP/Wiki × Full SAGSC, K-Means(X), SC(A), SGC+K-Means(A,X) × 10 seed); E2 dùng runtime E1; AB1/AB2/AB3 mỗi 20 run mới trên ACM/Wiki; E4 Cora 40 run. Tổng 220 final run nếu dùng lại 20 Full hợp lệ, nếu không là 240. Đối chiếu code gốc, warm-up, pilot, debug, clean-run không tính vào tổng này. Về số lượng thực nghiệm, đề bài bắt buộc ≥2 thực nghiệm chính theo phạm vi cốt lõi (có so sánh hiệu năng chính), ≥1 ablation mới, ≥1 dataset mới và ≥3 metric; phạm vi cụ thể cần xác nhận nếu chưa rõ.

**Cách đọc bảng:** Owner là người chịu trách nhiệm chính; cột Effort ghi số giờ dự kiến theo người, gồm cả hỗ trợ (K/T/D). Reviewer mặc định theo vòng T→review K, D→review T, K→review D; nếu reviewer cùng tham gia, thành viên còn lại kiểm tra độc lập, quyết định chung cả ba xác nhận. Deadline là hạn nghiệm thu, không phải ngày bắt đầu; các task cùng ngày thực hiện theo dependency. Dependency là các điều kiện cần trước khi nghiệm thu, không cấm chuẩn bị song song. Tick khi có deliverable, reviewer và link bằng chứng trong issue; blocker không tick. 00-05 thực hiện mỗi ngày. Mọi lần chạy máy tính riêng. Các task nghiên cứu có thể bắt đầu ngay sau 04-01; không đợi đến deadline mới thực hiện. Plan v2 có bảng phân bổ giờ bắt đầu sớm theo ngày, không đổi hạn nghiệm thu ở đây. Nếu đăng ký/phạm vi chưa được xác nhận, có thể chuẩn bị các phần không phụ thuộc phê duyệt nhưng giữ trạng thái pending, không coi gate phạm vi đã đạt.

### Rà tiến độ Trung và Khang ngày 08/12

**Có sản phẩm** nghĩa là đã thấy đầu ra trong repo. **Partial** nghĩa là mới có một phần đầu ra. Ô Done chỉ tick khi có đủ bằng chứng nghiệm thu và review theo quy tắc ở trên. Lần rà này dựa trên file và lịch sử Git.

### Bằng chứng phần Duy ngày 03/12

- `01-06`, `01-09`, `03-02`–`03-06`, `04-07`, `06-06`: cài môi trường bằng `uv sync --locked` và tải/đọc thành công ACM, DBLP, Wiki, Cora qua loader hiện có. Manifest và kiểm thử dữ liệu đã có. Còn xác nhận cài và tải độc lập từ thành viên khác.
- `04-03`, `04-04`, `05-01`, `05-04`, `05-05`, `06-01`, `06-02`, `07-01`: repo đã có đặc tả, cấu hình, graph/subspace và kiểm thử. Đã đối chiếu mỗi ablation chỉ đổi một khóa cấu hình so với Full. Xác nhận từng thành viên theo [nhật ký quyết định](research/method_spec.md#8-nhật-ký-quyết-định-kỹ-thuật-05-05).
- `02-05`: các mục IEEE trong `report/sections/` biên dịch thành bản nháp 5 trang.
- `04-05`, `04-06`, `05-02`, `06-03`, `06-04`, `07-02`: đã có [diễn giải](research/reading_Duy.md#affinity-và-spectral-embedding), hai module và test đối chứng. `uv run --locked pytest -q` đạt 190 test sau khi tải dữ liệu. Smoke seed 0 tạo embedding Full trên cả bốn bộ và AB1–AB3 trên ACM, AB2–AB3 trên Wiki. Wiki AB1 có một hàng $H$ bằng 0 và $d_M\approx8.26\times10^{-35}$, dưới ngưỡng DL-11. Ghi lỗi này khi chạy pilot và thống nhất cách xử lý cùng nhóm trước khi chạy final E3.

- Đã chuyển sáu file `.ipynb` và thêm cell setup. E2 đã đọc 20 run E1 trong lần kiểm tra local trước khi chuyển đổi. Mục `02-03` từng được tạm tick theo giả định của Duy. Checklist mới chờ log Run all trên Colab và xác nhận reviewer.

## WP00 — Project management & scope (02–11/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [x] | 00-01 | B | K | 02/12 | — | K 0.5 | Kiểm tra đăng ký SAGSC không trùng nhóm; lưu PDF gốc trong `paper/`, bằng chứng và trạng thái xác nhận thực tế. Duy xác nhận task đã xong. [Hồ sơ đăng ký](research/registration.md). |
| [x] | 00-02 | H | K | 02/12 | 00-01 | K 0.5, T 0.5, D 0.5 | Kiểm kê repo, source, tests, notebooks, dữ liệu, run, report, link public; phân loại Done/Partial/Blocked/Not started theo bằng chứng. [Biên bản kiểm kê trong lịch sử Git](https://github.com/NguyenVoTanDuy2006/DataMining-Clustering/blob/a149896b6f18aa709a8e18d0801c2a5866d06c9bede39e16d08686492aeb4976/docs/research/repo_inventory_2026-12-03.md). |
| [ ] | 00-03 | P | K | 02/12 | 00-02 | K 0.5 | Xác nhận với nhóm phạm vi E1/E2 (một phần Table 3/5, ba baseline, dùng chung lượt chạy), ba ablation, Cora; hỏi giảng viên nếu chưa rõ phạm vi. Không ghi đã duyệt khi chưa có bằng chứng. |
| [ ] | 00-04 | H | K | 02/12 | 00-03 | K 0.5, T 0.5, D 0.5 | Chốt phân công, reviewer, giờ làm, máy benchmark, issue và lịch; ghi việc phụ thuộc và người xử lý blocker. Chốt khả dụng từng người theo giờ công thực tế, điều chỉnh backlog và lịch nếu vượt; máy benchmark tạm chọn, chốt sau pilot. Đăng ký scope chưa có phản hồi vẫn là pending. |
| [ ] | 00-05 | H | K | 11/12 | 00-04 | K 1.5 | Cập nhật trạng thái và blocker cuối ngày; chỉ khóa mốc khi có bằng chứng; kiểm soát thay đổi phạm vi. Thực hiện hằng ngày 02–11/12 (không dồn đến hạn); cập nhật issue, giờ còn lại và blocker trước 22:00; ngày 11 trước giờ nộp. |

## WP01 — Repository & environment setup (02–03/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 01-01 | B/H | K | 02/12 | 00-02 | K 0.5 | Repo GitHub nhóm, đủ quyền cho ba thành viên; clone/push thử; public trước khi nộp. Không tạo repo mới nếu repo hiện tại dùng được. |
| [ ] | 01-02 | H | K | 02/12 | 01-01 | K 0.5 | Thống nhất branch/PR/review/merge; Trung và Duy không sửa chồng `baselines.py`; main có phiên bản tích hợp ổn định. **Có sản phẩm:** Các PR graph/SVD, method spec và infra đã merge vào master (PR #2–#4). |
| [ ] | 01-03 | H | T | 02/12 | 01-01 | T 0.5 | Khởi tạo/kiểm tra `src/`, `notebooks/`, `tests/`, `configs/`, `results/`, `report/`, `paper/`; khung package và cấu hình build/install đã có; xác minh import tại 01-06 và 02-01. **Có sản phẩm:** Cây thư mục và cấu hình build cho layout `src/` đã có (`707b3f0`). |
| [ ] | 01-04 | P/H | T | 02/12 | 01-01 | T 0.5 | Kiểm tra Python 3.12 theo plan (đề bài ≥3.9), uv và môi trường `.venv`; nếu môi trường hiện tại khác và hợp lệ thì ghi rõ thay đổi. |
| [ ] | 01-05 | H | T | 02/12 | 01-03, 01-04 | T 0.75 | Kiểm tra `pyproject.toml`, `uv.lock`; khai báo NumPy, SciPy, scikit-learn, wandb, pytest và dependency thực sự dùng cho dữ liệu/vẽ hình; không dùng thư viện thay thế implementation SAGSC. Sync môi trường local đầu tiên và kiểm tra import dependency trước smoke ngày 02/12; dùng lockfile hiện có nếu hợp lệ; khai báo package build/install và dependency hỗ trợ thực sự cần thiết; không yêu cầu TensorFlow ở môi trường chính. **Có sản phẩm:** [Dependency và cấu hình build](../pyproject.toml), [lockfile](../uv.lock) (`707b3f0`). |
| [ ] | 01-06 | H | T | 03/12 | 01-05 | T 0.75 | Cài từ lockfile (`uv sync --locked` nếu cấu hình uv tương thích); kiểm tra import, phiên bản, package local; một người khác clone và cài độc lập thành công. |
| [ ] | 01-07 | H | T | 02/12 | 01-01 | T 0.25 | `.gitignore` loại `.venv`, cache, dữ liệu lớn, credentials, file tạm; `.env.example`/hướng dẫn biến môi trường nếu cần; không commit token W&B/HF/Kaggle. |
| [ ] | 01-08 | H | T | 02/12 | 01-03 | T 0.25 | Thống nhất đường dẫn tương đối, data root/config, output directories; không hard-code đường dẫn cá nhân; xác minh clone sạch ở 01-06 và 12-01. |
| [ ] | 01-09 | B/H | T | 03/12 | 01-06, 01-08 | T 0.5 | README ban đầu có setup, lệnh chạy notebook/test, thông tin thành viên/MSSV hoặc mục còn thiếu cần điền; kiểm tra lệnh thực tế. **Có sản phẩm:** [README](../README.md) có lệnh setup/test/notebook và trạng thái thực nghiệm (`45a2f42`). |
| [ ] | 01-10 | H | T | 02/12 | 01-04, 00-04 | T 0.25 | Ma trận môi trường: local dev, benchmark, author, Colab, clean clone; ghi Python/dependency, đường dẫn, cách chạy, quyền và người phụ trách; ghi máy dự kiến, khóa máy tại 08-05/06. |

Smoke test: `uv sync --locked` (sau khi có lockfile), `uv run python --version`, `uv run python -c "import numpy, scipy, sklearn, wandb, graph, subspace"`, `uv run pytest tests/` khi có test suite. Không giả định đã chạy.

## WP02 — Notebook, W&B, Colab và LaTeX setup (02–09/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 02-01 | B/H | D | 08/12 | 01-05 | D 0.75 | Tạo mẫu E1 .ipynb với cell setup, phiên bản Python/dependency, Git commit và import từ src/. Sau smoke 02-03, tích hợp năm notebook còn lại trong 02-07. |
| [ ] | 02-02 | H | T | 02/12 | 01-05, 01-07 | T 0.5 | Tạo/kiểm tra W&B entity/project, quyền thành viên, authentication và project public; chạy một smoke run có config/metric/ID, phân biệt stage smoke. **Partial:** Có tên project trong [README](../README.md) và mã tracking. README ghi chưa đồng bộ online. |
| [ ] | 02-03 | H | D | 08/12 | 02-01 | D 0.75 | Run all mẫu E1 trên Colab CPU sạch; kiểm tra Python, dependency, import source ở commit cố định và một mẫu dữ liệu/kết quả; lưu log. |
| [ ] | 02-04 | H | D | 02/12 | 01-01 | D 0.75 | Chuẩn bị IEEE conference template, compiler LaTeX và bibliography; build PDF mẫu, thử trích dẫn/hình/bảng/công thức; ghi cách build. |
| [ ] | 02-05 | H | D | 03/12 | 02-04 | D 0.5 | Khung báo cáo đủ Abstract, Introduction, Methodology, Critical Analysis, Experimental Reproduction, Conclusion, References; phân chia file/chương để viết song song. |
| [ ] | 02-06 | H | T | 04/12 | 02-02, 08-03 | T 0.5 | Thử output CSV, hình và W&B trên pipeline nhỏ; thư mục output được tạo tự động, không phụ thuộc trạng thái notebook trước đó. |
| [ ] | 02-07 | H | D | 09/12 | 02-03, 01-08 | D 0.75 | Hoàn thiện sáu .ipynb theo mẫu E1. Tách chế độ đọc kết quả và chạy lại khi áp dụng. Thử tải dữ liệu và artifact từ runtime Colab mới, kiểm tra checksum và schema. E2 đọc kết quả E1, ba ablation ghép Full theo dataset/config/seed, E4 tự chuẩn bị Cora khi tái chạy. Lưu kết quả ở nguồn truy cập được sau khi phiên kết thúc. |

## WP03 — Dataset preparation (02–03/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 03-01 | B/P | T | 02/12 | 00-03 | T 0.75 | Tìm nguồn ACM/DBLP/Wiki/Cora; kiểm tra bản phát hành, nguồn HF/Kaggle nếu dữ liệu lớn, quyền phân phối; không âm thầm thay dataset. Nếu phải host dữ liệu lớn mới, chỉ phát hành khi được phép phân phối; README có link truy cập public đúng phiên bản. **Partial:** Có nguồn cho bốn bộ trong [manifest](../configs/datasets_manifest.json). Cần xác minh quyền truy cập và phân phối theo tiêu chí. |
| [ ] | 03-02 | H | T | 03/12 | 03-01 | T 1 | Manifest cho 4 tập: URL, phiên bản, SHA-256, n/edges/d/k, tính đối xứng, self-loop, cách đếm cạnh; so Table 2 và giải thích sai khác. **Có sản phẩm:** [Manifest dataset](../configs/datasets_manifest.json) liệt kê bốn bộ và thông tin kiểm tra phiên bản/checksum (`9ad35f3`). |
| [ ] | 03-03 | B/H | T | 03/12 | 03-01, 01-08 | T 1.5 | Viết/kiểm tra hàm tải và đọc dữ liệu có thể gọi từ notebook Colab; xử lý cache, đường dẫn, lỗi file/checksum; không cần file tay bí mật. **Có sản phẩm:** [Loader](../src/data.py) và [test](../tests/test_data.py) (`9ad35f3`). |
| [ ] | 03-04 | H | T | 03/12 | 03-03 | T 0.5 | Chuẩn hóa định dạng A, X, y: node order nhất quán, shape đúng, sparse adjacency khi phù hợp, feature hữu hạn, nhãn hợp lệ. **Có sản phẩm:** Chuẩn hóa đầu ra qua [loader](../src/data.py) và kiểm tra trong [test dữ liệu](../tests/test_data.py). |
| [ ] | 03-05 | H | T | 03/12 | 03-04 | T 0.5 | Quy định xử lý self-loop, cạnh trùng, đối xứng, feature preprocessing, dtype; tránh densify A; không dùng nhãn để học representation. |
| [ ] | 03-06 | H | T | 03/12 | 03-02, 03-05, 01-06 | T 0.75 | Test loader cả 4 dataset, người khác tải/đọc lại ít nhất ACM và Cora theo README; lưu thống kê để dùng trong báo cáo. **Partial:** Đã có [test dữ liệu](../tests/test_data.py). Còn cần bằng chứng tải/đọc độc lập ACM và Cora. |

## WP04 — Paper study & technical research (02–04/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 04-01 | B/P | K | 02/12 | 00-02 | K 1.5, T 1.5, D 1.5 | Đọc toàn paper, ghi câu hỏi/công thức khó, hiểu input/output và hai đóng góp chính; không chỉ đọc phần được giao. Mỗi người ghi chú riêng, giải thích một công thức khó; không cần tạo file nếu đã có bằng chứng tương đương. **Partial:** Có [ghi chú Duy](research/reading_Duy.md), [ghi chú Trung](research/reading_Trung.md) và [phân tích phương pháp của Khang](research/complexity_Khang.md). Cần xác nhận phần đọc và giải thích công thức của mỗi người. |
| [ ] | 04-02 | B | D | 04/12 | 04-01 | D 1.5 | Bối cảnh, motivation, bài toán, ví dụ thực tế; phân tích LSR và SGC (ý tưởng, hạn chế, ảnh hưởng thực tế); phân biệt đóng góp lý thuyết/kỹ thuật/thực nghiệm. [Bản nháp của Duy](research/reading_Duy.md#bản-nháp-04-02). |
| [ ] | 04-03 | B | K | 03/12 | 04-01 | K 1.5 | Attributed graph, GCN/SGC, Laplacian, propagation S^p X, self-loop, degree, p và oversmoothing; giải thích bằng ví dụ nhỏ. **Có sản phẩm:** Khang ghi graph propagation và ví dụ trong [đặc tả](research/method_spec.md) và [bản nháp Methodology](../report/sections/02_methodology.tex). |
| [ ] | 04-04 | B | K | 03/12 | 04-01 | K 2 | Subspace, self-expressive property, objective, orthogonal constraints, nghiệm từ truncated SVD, C=UUᵀ, điều kiện rank. **Có sản phẩm:** Khang phân tích objective và truncated SVD trong [bản nháp Methodology](../report/sections/02_methodology.tex). |
| [ ] | 04-05 | B | D | 03/12 | 04-01 | D 2 | Quadratic kernel, bias, explicit feature map, số chiều, M=QQᵀ không âm và đối xứng; suy dẫn và ví dụ số. |
| [ ] | 04-06 | B | D | 03/12 | 04-01, 04-05 | D 2 | Spectral clustering/NJW, degree affinity, D⁻¹/²Q, SVD thay eigendecomposition, bỏ vector đầu, chọn k vector sau. |
| [ ] | 04-07 | B | T | 03/12 | 04-01 | T 1 | K-Means, ACC/Hungarian, NMI, ARI, ý nghĩa và đơn vị; lý do không dùng nhãn để fit. **Có sản phẩm:** [Ghi chú của Trung](research/reading_Trung.md) về K-Means và metrics (`07bff89`). |
| [ ] | 04-08 | B | K | 04/12 | 04-03, 04-04, 04-05, 04-06 | K 1.5, T 1, D 0.5 | K time complexity, T space complexity, D hỗ trợ từng bước; giải thích n,d,k,p,m, so LSR/SGC; nêu giả định và tránh ma trận n×n. Tách độ phức tạp theo module, đối chiếu Table 1, ghi giả định sparse/dense, chi phí đồ thị đầu vào và chi phí SVD; phân biệt biểu thức tác giả báo cáo và phân tích bổ sung của nhóm. **Partial:** Khang có [ghi chú time complexity](research/complexity_Khang.md) (`3063141`). Trung bổ sung space complexity vào [Methodology](../report/sections/02_methodology.tex) (`45a2f42`). |
| [ ] | 04-09 | P | T | 04/12 | 04-01 | T 1 | Đọc Table 2–5/Figure 2/4/5, cấu hình thực nghiệm, Nemenyi và heuristic p; hiểu và phân tích, không yêu cầu chạy lại hai hình 4/5. |
| [ ] | 04-10 | B | D | 04/12 | 04-02, 04-08, 04-09 | D 1 | ≥3 điểm mạnh có căn cứ, ≥2 hạn chế, giả định, ≥2 hướng mở; cả nhóm phản biện; cập nhật sau thực nghiệm. |

## WP05 — Technical specification (02–03/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 05-01 | B/H | K | 03/12 | 04-03, 04-04, 04-05, 04-06, 05-03 | K 1 | Chốt ký hiệu, shape, objective, pipeline và pseudo-code; sơ đồ tự vẽ; mỗi module giải thích làm gì/tại sao/cách hoạt động. Bao phủ các tính chất lý thuyết thực sự có trong paper; giải thích trực quan nếu có bổ đề/định lý/chứng minh, không tự tạo định lý. Đặc tả nháp interface trước 02/12, chốt toán 03/12. **Có sản phẩm:** [Đặc tả SAGSC](research/method_spec.md) và [test đối chiếu công thức](../tests/test_method_checks.py) (`bba5479`). |
| [ ] | 05-02 | H | D | 03/12 | 04-05, 04-06 | D 0.75 | Kiểm chứng thứ tự chuẩn hóa affinity theo shape và hệ số feature map theo kernel; ghi diễn giải/suy dẫn, test trực tiếp trên ma trận nhỏ; không sửa paper âm thầm. Với Q n×m, kiểm tra D⁻¹/²Q và đối chiếu kernel trực tiếp (uᵢᵀuⱼ+b)², cả b=0 và b=1/√2; ghi nhận sai khác ký hiệu/hệ số nếu có. |
| [ ] | 05-03 | H | K | 02/12 | 00-04 | K 0.75 | Interface loader/graph/subspace/kernel/spectral/model/baseline/metrics/tracking: kiểu dữ liệu, shape, tham số, seed, return, lỗi. Cả ba đồng thuận trước khi code song song. |
| [ ] | 05-04 | P/H | K | 03/12 | 05-01, 05-02 | K 0.5, T 0.5, D 0.5 | Chốt Full/NoBias/NoAffinityNorm/RandomWalk, quy tắc giữ cố định các thành phần khác; cấu hình p/k/b/seed/SVD/KMeans và xử lý trường hợp rank không đủ. |
| [ ] | 05-05 | H | K | 03/12 | 05-04, 04-07 | K 0.5, T 0.25, D 0.5 | Technical decision log trong method_spec.md: ghi Eq./Algorithm nguồn, shape, cách giải quyết bất nhất, lý do và test đối chiếu; chốt self-loop, SVD rank/solver, kernel coefficients, D⁻¹/²Q, vector selection, có/không row-L2 sau spectral, KMeans, dtype/tolerance, zero degree. Không khẳng định paper dùng lựa chọn chưa xác minh; Duy chịu phần kernel/spectral, Trung metrics/config. **Có sản phẩm:** [Decision log](research/method_spec.md) do Khang viết, có cập nhật của Trung (`07bff89`). |

## WP06 — Implementation (03–04/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 06-01 | B | K | 03/12 | 05-03, 04-03 | K 1.5 | `graph.py`: self-loop, degree, symmetric/random-walk normalization, p-hop propagation bằng phép nhân sparse/dense thích hợp. **Có sản phẩm:** [Graph propagation](../src/graph.py) với symmetric/random-walk và [test](../tests/test_graph.py) (`3267d00`). |
| [ ] | 06-02 | B | K | 03/12 | 05-03, 04-04 | K 1 | `subspace.py`: lấy k left singular vectors, kiểm tra rank/shape, seed; không lập C n×n trong pipeline. **Có sản phẩm:** [Truncated SVD](../src/subspace.py) và [test](../tests/test_subspace.py) (`3267d00`). |
| [ ] | 06-03 | B | D | 03/12 | 05-02, 05-03 | D 1.5 | `kernel.py`: feature map có/không bias, tính degree affinity ngầm qua Q(Qᵀ1), không lập M n×n. |
| [ ] | 06-04 | B | D | 03/12 | 06-03, 05-05 | D 1.5 | `spectral.py`: chuẩn hóa hàng, xử lý degree không hợp lệ, SVD k+1, bỏ vector đầu, trả embedding n×k, hỗ trợ AB2. Phân biệt nhân D⁻¹/² bên trái với chuẩn hóa L2 từng hàng embedding; quy tắc L2 phải ghi rõ ở decision log, không tự ngầm thêm. |
| [ ] | 06-05 | B | K | 04/12 | 06-01, 06-02, 06-03, 06-04, 05-05 | K 1.5 | `model.py`: ghép graph→SVD→kernel→spectral→K-Means, Full mặc định; config ba ablation và trả nhãn/embedding theo interface. **Blocked:** Đã có graph và SVD. Việc ghép model còn chờ kernel/spectral (06-03, 06-04). |
| [ ] | 06-06 | B | T | 03/12 | 04-07, 05-03 | T 0.75 | `metrics.py`: Hungarian ACC, NMI, ARI; thống nhất fraction/% và tham số NMI. **Có sản phẩm:** [ACC, NMI, ARI](../src/metrics.py) và [test](../tests/test_metrics.py) (`d325199`). |
| [ ] | 06-07 | P | T | 04/12 | 06-01, 05-03 | T 1 | Baseline K-Means(X) và SGC+K-Means(A,X); seed, k, p và preprocessing công khai. Thống nhất interface trước khi sửa baselines.py, branch riêng; ghi rõ cùng p là lựa chọn nhóm, không phải baseline tối ưu của tác giả. **Có sản phẩm:** [K-Means(X) và SGC+K-Means(A,X)](../src/baselines.py) với [test](../tests/test_baselines.py) (`b620456`). |
| [ ] | 06-08 | P | D | 04/12 | 06-07 | D 0.75 | SC(A), tích hợp `baselines.py`, review cấu hình input từng baseline; ghi điểm không trùng thiết lập tối ưu của paper. |
| [ ] | 06-09 | B | K | 04/12 | 06-05, 06-06, 06-08 | K 0.5, T 0.5, D 0.5 | Docstring hàm quan trọng nêu mục đích, tham số, giá trị trả về; tự viết SAGSC từ paper, không sao chép code tác giả. |

## WP07 — Testing & integration (03–05/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 07-01 | H | K | 03/12 | 06-01, 06-02 | K 1 | Test graph: ma trận tính tay, self-loop, symmetric/random-walk, propagation; test SVD: UᵀU≈I, reconstruction error so SVD đầy đủ. **Có sản phẩm:** [Test graph](../tests/test_graph.py) và [test SVD](../tests/test_subspace.py) (`3267d00`). |
| [ ] | 07-02 | H | D | 03/12 | 06-03, 06-04 | D 0.75 | Test Q Qᵀ so kernel trực tiếp hai bias, tính degree ngầm so tổng hàng M, normalization, spectral subspace so đối chiếu trực tiếp (tính đến sign/rotation). |
| [ ] | 07-03 | H | T | 04/12 | 03-06, 06-06, 08-03 | T 0.75 | Test data shape/order, ACC khi hoán vị nhãn, metric hợp lệ, tracking và ghi kết quả. |
| [ ] | 07-04 | H | K | 04/12 | 06-05, 07-01, 07-02 | K 0.5, D 0.5 | Test edge cases: node cô lập/self-loop, rank thiếu, k không hợp lệ, zero degree, NaN/Inf; báo lỗi hoặc xử lý có giải thích. |
| [ ] | 07-05 | H | K | 04/12 | 07-01, 07-02, 07-03, 07-04, 07-07, 08-02 | K 1 | End-to-end trên đồ thị nhỏ và ACM, Full + ba baseline; output đúng n nhãn, embedding hữu hạn, metric/runtime hợp lệ; chạy test suite. |
| [ ] | 07-06 | H | K | 05/12 | 07-05, 08-01, 08-03, 08-10 | K 1.5, T 1.5, D 1.5 | Khang pilot E1 trên ba tập và AB3, Trung E4 Cora và E2 đọc artifacts E1, Duy AB1/AB2 ACM/Wiki seed 0; sáu notebook phải có cell thực thi runner/đọc kết quả và Markdown giải thích từng bước. Kiểm tra cả bốn phương pháp trong E1/E4, ba ablation và nguồn Full; kiểm tra tích hợp notebook với runner khi chạy pilot. Chỉ chạy final khi qua gate; ghi blocker nếu chưa đạt. |
| [ ] | 07-07 | H | D | 04/12 | 06-08, 03-06 | D 0.5, T 0.5 | Test tích hợp từng baseline trên đồ thị nhỏ/ACM; K-Means chỉ X, SC chỉ A, SGC dùng A,X; kiểm tra k, shape, seed, input không đổi; Trung kiểm tra hai baseline mình viết. |
| [ ] | 07-08 | H | K | 05/12 | 07-05 | K 0.5 | Lặp Full và từng baseline cùng seed/config/máy trên mẫu nhỏ; kiểm tra nhãn bất biến theo hoán vị hoặc ACC/NMI/ARI trong tolerance đã công khai, embedding theo subspace/sign; ghi sai số và nguyên nhân nếu không lặp chính xác. |

## WP08 — Experiment infrastructure & protocol (04–05/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 08-01 | P/H | T | 04/12 | 05-04, 05-05, 03-02 | T 0.5 | `configs/experiments.json`: ma trận cấu hình, seed 0–9, ACM/DBLP p=2, Wiki p=4, Cora p=2 k=7; k=số lớp benchmark, n_init=20, tham số SVD tường minh. **Có sản phẩm:** [Cấu hình thực nghiệm](../configs/experiments.json) (`94651a7`). |
| [ ] | 08-02 | H | T | 04/12 | 06-05, 06-06, 06-08, 08-01, 08-03, 08-10 | T 1 | Hàm/runner dùng chung gọi loader, model/baseline, timer, metrics, lưu raw và W&B; notebook gọi được từng thực nghiệm, markdown từng bước. Không bắt buộc tạo framework riêng. Đặt runner dùng chung ở src/ (ví dụ runner.py, hoặc hàm hiện có tương đương), không tạo framework; các notebook gọi runner, có hướng dẫn chế độ reproduce và đọc artifacts. **Partial:** Có [runner](../src/runner.py) và [test](../tests/test_runner.py) (`c3fb868`). Chờ tích hợp SAGSC và SC(A). |
| [ ] | 08-03 | B/H | T | 04/12 | 02-02, 08-10 | T 0.75 | `tracking.py`: run ID, stage, dataset/checksum, method, variant, seed, hyperparams, normalization, commit, environment, metrics, runtime, source ID; W&B finish và raw CSV/JSON. Bản ghi lỗi không được coi là run thành công; bảo đảm raw lưu trước upload, đồng bộ W&B sau khi lỗi mạng, không đếm run hai lần. **Partial:** Có [tracking](../src/tracking.py) và [test](../tests/test_tracking.py) (`94651a7`). Còn thiếu bằng chứng đồng bộ W&B cho các run đã ghi. |
| [ ] | 08-04 | H | T | 05/12 | 08-02 | T 0.5 | Quy tắc run key, phát hiện duplicate/missing/failed run, resume/retry, giữ lịch sử; không đếm pilot/clean-run vào final. |
| [ ] | 08-05 | P/H | T | 05/12 | 01-10, 08-02 | T 0.5 | Runtime protocol: máy, CPU/RAM/GPU nếu dùng, số luồng, phiên bản, warm-up; timer từ dữ liệu ở RAM đến nhãn, loại I/O/metric/upload; chạy tuần tự, không tranh chấp tài nguyên. Ghi tên máy/chủ máy hoặc instance cụ thể, hệ điều hành, BLAS/thread limit; 12 warm-up E1 (mỗi phương pháp/tập), không tính vào final. Nếu không giữ được cùng máy, đo lại các phép so runtime bị ảnh hưởng. **Có sản phẩm:** [Giao thức đo runtime](research/runtime_protocol.md) (`c3fb868`). |
| [ ] | 08-06 | H | T | 05/12 | 07-06, 08-05 | T 0.5 | Dựa pilot dự báo thời gian máy và RAM cho 120+100 run, đặt lịch theo dataset; nếu không đủ máy, báo blocker trước khi benchmark. Tính tổng thời gian dự kiến từ pilot theo từng dataset/method/variant, cộng warm-up, code gốc, chạy lại, clean-run 10/12 và dự phòng; kiểm tra cả RAM peak/khả năng tránh OOM. Chốt lịch máy 06–07/12 hoặc báo blocker và điều chỉnh scope hợp lệ. |
| [ ] | 08-07 | H | K | 05/12 | 07-06, 07-08, 08-04, 08-05, 08-06, 06-09 | K 0.5 | Khóa commit/config, tiêu chí correctness (unit/functional/numerical/scientific reproduction); không tự áp ngưỡng sai lệch 5%. Khóa commit trước final; thay đổi ảnh hưởng kết quả phải chạy lại phần liên quan và ghi phiên bản mới. |
| [ ] | 08-08 | B/H | K | 05/12 | 06-05, 07-05 | K 1 | Sau khi bản tự viết có, tạo môi trường riêng cho code gốc; lưu repo/commit/dependencies và input phù hợp; pilot hoặc ghi lỗi/cách xử lý. Đây là task setup/pilot; chỉ đánh Done khi môi trường sẵn sàng và chạy thử thành công; lỗi ghi Blocked và xử lý tiếp 09-11. |
| [ ] | 08-09 | H | T | 04/12 | 04-09 | T 0.75 | Nhập giá trị Table 3/5 vào `paper_reference.csv`, gồm mean/std/metric/method/dataset/đơn vị; Duy đối chiếu PDF. **Partial:** Có [bảng số gốc](../results/tables/paper_reference.csv) (`94651a7`). Chờ Duy đối chiếu PDF. |
| [ ] | 08-10 | H | T | 04/12 | 05-03 | T 0.5 | Chốt schema raw/result, unique run key (dataset checksum, method/variant, seed, config hash, commit, stage), đơn vị, failure status, W&B ID và source ID; định dạng artifacts/đường tải công khai, script kiểm tra đủ tổ hợp và không trùng. |

## WP09 — Experimental reproduction (06–07/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 09-01 | P | K | 06/12 | 08-07, 08-09 | K 1 | E1 ACM: đủ 40 final run, ACC/NMI/ARI/runtime; lưu W&B ID. **Chưa thấy kết quả:** Bảng tổng hợp trên master chưa có lượt ACM. |
| [ ] | 09-02 | P | T | 06/12 | 08-07, 08-09 | T 1 | E1 DBLP: đủ 40 final run, đúng dataset checksum và giao thức timer. **Partial: 20/40 lượt DBLP.** Đủ seed 0–9 cho K-Means và SGC+K-Means. Còn thiếu SAGSC, SC(A) và W&B ID. [CSV](../results/tables/runs_summary.csv) (`daf4d47`). |
| [ ] | 09-03 | P | D | 06/12 | 08-07, 08-09 | D 1 | E1 Wiki: đủ 40 final run, k=17, metric hợp lệ. |
| [ ] | 09-04 | B/P | K | 07/12 | 09-01, 09-02, 09-03 | K 1 | `01_main_quality.ipynb`: tổng hợp E1, 120 run, mean±std, so Table 3 trong phạm vi chọn. Giữ E1 là notebook chính so quality; không trộn kết quả code gốc vào raw final nhóm; 09-13 thêm đối chiếu có nguồn riêng. |
| [ ] | 09-05 | B/P | T | 07/12 | 09-04 | T 0.75 | `02_runtime_comparison.ipynb`: E2 đọc 120 run E1 theo cùng timer, tạo bảng/hình và so Table 5; ghi giới hạn khác máy/framework. Tính mean±std, độ lệch tương đối từng phương pháp/tập; E2 là notebook riêng nhưng không giả lập thêm run độc lập; lưu link E1 và W&B filter. **Partial:** [Notebook E2](../notebooks/02_runtime_comparison.ipynb) đọc kết quả E1 (`f61ecb4`). Nguồn hiện có 20/120 lượt E1. |
| [ ] | 09-06 | B/P | D | 07/12 | 09-09 | D 1 | AB1 `03_kernel_ablation.ipynb`: NoBias b=0, 20 run mới; Full đối chứng đúng seed/dataset, câu hỏi và giả thuyết. |
| [ ] | 09-07 | P | D | 07/12 | 09-09 | D 1 | AB2 `05_affinity_normalization_ablation.ipynb`: bỏ degree normalization, 20 run mới, giữ vector selection và các yếu tố còn lại. |
| [ ] | 09-08 | P | K | 07/12 | 09-09 | K 1 | AB3 `06_graph_normalization_ablation.ipynb`: random-walk thay symmetric, 20 run mới, các tham số còn lại giữ cố định. **Chưa thấy kết quả:** Graph hỗ trợ RandomWalk. Notebook AB3 còn là khung và chưa có lượt AB3 trong CSV trên master. |
| [ ] | 09-09 | H | D | 07/12 | 09-01, 09-03 | D 0.5 | Xác minh 20 Full đối chứng dùng chung của E3; nếu không khớp, chạy thêm 20 Full, cập nhật tổng và ID; không nhân bản quan sát. Thực hiện trước chạy ablation; Full phải khớp checksum, commit/config và seed; nếu thiếu, chạy bổ sung trước phân tích E3. |
| [ ] | 09-10 | B/P | T | 07/12 | 08-07 | T 2 | `04_new_dataset.ipynb`: Cora × 4 method × 10 seed = 40 run; p=2 định trước, k=7, dùng toàn graph; nêu lý do chọn Cora. **Partial: 20/40 lượt Cora.** Đủ seed 0–9 cho K-Means và SGC+K-Means. Còn thiếu SAGSC, SC(A) và W&B ID. [Notebook E4](../notebooks/04_new_dataset.ipynb) · [CSV](../results/tables/runs_summary.csv). |
| [ ] | 09-11 | B | K | 07/12 | 08-08 | K 2.5 | Đối chiếu code tác giả với code nhóm (dự kiến 10 seed × 3 tập), cùng input/cấu hình khi khả thi, lưu môi trường/commit riêng; nếu chưa chạy được, tiếp tục xử lý và báo cáo phần thiếu, không xem là đã đáp ứng. Yêu cầu đối chiếu là bắt buộc; nếu code tác giả không chạy, giữ Blocked, báo giảng viên và lưu bằng chứng, không coi log lỗi là hoàn thành. Chỉ chạy nguyên bản hoặc wrapper đối chiếu, không lấy làm nền cho code nhóm. **Chưa thấy bằng chứng chạy:** Chưa có kết quả đối chiếu code tác giả trên master. |
| [ ] | 09-12 | B/H | T | 07/12 | 09-04, 09-05, 09-06, 09-07, 09-08, 09-10, 09-13 | T 0.75 | Audit 220/240 final run, mỗi cấu hình đủ seed và raw/W&B; phân biệt stage; không chọn seed đẹp. Audit cả code tác giả ở stage riêng và các run đối chứng; dùng một W&B project public, không tạo run E2 giả; link filter cho E2 tham chiếu run E1. |
| [ ] | 09-13 | H | K | 07/12 | 09-11, 09-04 | K 0.75 | Tích hợp bảng đối chiếu code tác giả vào 01_main_quality.ipynb như một phần E1 (không mở thí nghiệm độc lập); link raw/W&B, input/config/commit/môi trường code gốc và lệnh tái tạo. Nếu chưa chạy được, task Blocked; không thay kết quả bằng số paper. |

## WP10 — Results analysis (08/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 10-01 | B | K | 08/12 | 09-04, 09-13 | K 1 | E1 bảng paper/code gốc/code nhóm, ACC/NMI/ARI mean±std, chênh điểm phần trăm và độ lệch tương đối mỗi chỉ số; nếu mẫu gốc=0, relative N/A. Chênh lệch có dấu group−paper (điểm phần trăm), relative = 100×abs(group−paper)/abs(paper); code gốc ghi cột riêng nếu có kết quả thật. |
| [ ] | 10-02 | B | T | 08/12 | 09-05 | T 1 | E2 runtime mean±std, độ lệch tương đối, đơn vị và giới hạn khác máy/timer/framework; không suy diễn tốc độ tuyệt đối khi không tương đương. |
| [ ] | 10-03 | B | K | 08/12 | 10-01, 10-02 | K 1.5 | Phân tích sai lệch có giả thuyết, thử nghiệm/bằng chứng, kết luận hoặc chưa xác minh: dataset/preprocessing, p, SVD/KMeans, kernel, phiên bản, seed. |
| [ ] | 10-04 | B/P | D | 08/12 | 09-06, 09-07, 09-08 | D 1.5, K 1 | AB1–AB3: mỗi biến thể có paired delta theo seed, bảng/hình, giải thích vai trò thành phần; K phân tích AB3, D tổng hợp; không ép kết luận theo giả thuyết. |
| [ ] | 10-05 | B | T | 08/12 | 09-10 | T 1 | Cora: bảng so bốn phương pháp, ≥3 metric, phân tích kết quả và giới hạn generalization, k/p, đặc điểm dữ liệu. So đặc điểm Cora với dataset gốc; phân tích ít nhất hai quan sát cụ thể, có thể thêm bảng theo cụm nếu hữu ích, không bắt buộc thêm thực nghiệm. |
| [ ] | 10-06 | H | T | 08/12 | 09-12, 10-01, 10-02, 10-04, 10-05 | T 0.75 | Audit từng bảng/hình theo CSV, run ID, config, đơn vị và commit; khóa số liệu, tránh nhập tay lại, lưu kết quả có thể tải/tái tạo. |
| [ ] | 10-07 | B | D | 08/12 | 04-10, 10-03, 10-04, 10-05 | D 1 | Cập nhật critical analysis: ≥3 điểm mạnh, ≥2 hạn chế, giả định và ≥2 hướng mở có căn cứ paper/nhóm. |
| [ ] | 10-08 | H | K | 08/12 | 10-03, 10-04, 10-05 | K 0.5 | Bảng claim→evidence: chất lượng, tốc độ và khả năng mở rộng; đối chiếu E1/E2/E3/E4, nêu điều được/không được kiểm chứng, không suy rộng sang graph lớn/10 baseline chưa chạy. |

## WP11 — IEEE report (04–09/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 11-01 | B | D | 04/12 | 04-02, 02-05 | D 1 | Introduction: vấn đề, ví dụ thực tế, ≥2 phương pháp tiền nhiệm và hạn chế, đóng góp. [Bản nháp trong báo cáo](../report/sections/01_introduction.tex). |
| [ ] | 11-02 | B | K | 08/12 | 05-05, 04-08, 06-05, 02-05 | K 2.5, T 1, D 2 | Methodology: K graph/subspace/SVD/time; D kernel/affinity/spectral; T KMeans/space; toàn ký hiệu, objective, sơ đồ tự vẽ, lý thuyết, complexity và so tiền nhiệm. Draft 04/12, bản hoàn chỉnh 08/12; người viết module chịu trách nhiệm nội dung tương ứng; đối chiếu quyết định toán và test. **Partial:** [Bản nháp Methodology](../report/sections/02_methodology.tex) có graph, subspace/SVD và time complexity của Khang, cùng phần K-Means/space complexity của Trung. |
| [ ] | 11-03 | B | D | 08/12 | 10-07 | D 1 | Critical Analysis đầy đủ theo WP04/10. Draft 04/12; hoàn thiện 08/12 sau E1–E4; giữ rõ nhận định paper và nhận định nhóm. |
| [ ] | 11-04 | B | K | 08/12 | 10-06, 10-08 | K 1.5, T 1.5, D 1.5 | Experimental Reproduction: scope, datasets, baselines, metrics/protocol, E1/E2/E3/E4, code tác giả, relative deviation, phân tích sai lệch. K/T/D tự viết phần đã phân công. **Partial:** Trung bổ sung [bản nháp thực nghiệm](../report/sections/04_experimental_reproduction.tex) (`45a2f42`). Còn thiếu kết quả đầy đủ và đối chiếu code tác giả. |
| [ ] | 11-05 | B | D | 09/12 | 11-01, 11-02, 11-03, 11-04 | D 0.75 | Abstract khoảng nửa trang, Conclusion: kết quả, điều học được, khó khăn, hướng phát triển; tổng hợp dữ liệu thật. |
| [ ] | 11-06 | B | D | 09/12 | 11-01, 11-02, 11-03, 11-04 | D 0.75 | IEEE citations và bibliography: bài gốc + ≥5 tài liệu liên quan khác, kiểm tra link/metadata, tất cả trích dẫn khớp. |
| [ ] | 11-07 | B | D | 09/12 | 11-05, 11-06 | K 0.5, D 0.5 | Mọi công thức đánh số và giải thích ký hiệu; mọi hình/bảng có caption và được tham chiếu; hình tự vẽ; ngôn ngữ thống nhất. Nếu viết tiếng Việt, giữ thuật ngữ tiếng Anh và chú thích lần đầu; không chép hình bài báo. |
| [ ] | 11-08 | B | D | 09/12 | 11-07 | D 0.75 | Build sạch `Report.pdf` tại root, IEEE 10–15 trang không kể references/phụ lục; không TODO, lỗi citation/figure, dữ liệu giả. |
| [ ] | 11-09 | H | T | 09/12 | 11-08, 10-06 | T 0.5 | Kiểm tra mọi số trong PDF khớp bảng/hình đã khóa; review chéo nội dung; chủ phần sửa lỗi. |

## WP12 — Quality assurance, publishing & submission (10–11/12)

| Done | ID | Loại | Owner | Hạn | Depends on | Effort (h) | Công việc, đầu ra và điều kiện nghiệm thu |
|---|---|---|---|---|---|---|---|
| [ ] | 12-01 | H | K | 10/12 | 08-07, 11-09 | K 0.75 | Clone sạch tại commit ứng viên, cài theo README/lockfile, chạy test suite; log môi trường/commit; không dựa file cá nhân. |
| [ ] | 12-02 | B | K | 10/12 | 12-01, 02-07 | K 0.75 | Run all notebook 01/06 trên Colab từ runtime sạch, có markdown, ghi log và kiểm tra kết quả. |
| [ ] | 12-03 | B | T | 10/12 | 12-02, 02-07 | T 0.75 | Run all notebook 02/04 trên Colab từ runtime sạch; E2 tái tạo được artifacts từ E1 hoặc tải artifact đã công khai theo hướng dẫn. |
| [ ] | 12-04 | B | D | 10/12 | 12-02, 02-07 | D 0.75 | Run all notebook 03/05 trên Colab từ runtime sạch; đối chứng truy nguồn, không thiếu file. |
| [ ] | 12-05 | B | D | 10/12 | 12-02, 12-03, 12-04, 02-07 | D 1 | Thêm sáu link Open in Colab trỏ đến notebook .ipynb đã commit trên GitHub. Nhờ thành viên khác kiểm tra quyền xem, đúng phiên bản và chạy được từ runtime mới. Dùng Colab Secrets khi cần ghi W&B. |
| [ ] | 12-06 | B | T | 10/12 | 09-12, 10-06 | T 0.5 | W&B public project, đầy đủ run thực nghiệm và link tương ứng từng notebook, không lộ secrets. **Partial:** Cột W&B ID còn trống ở cả 40 lượt trong [CSV hiện tại](../results/tables/runs_summary.csv). |
| [ ] | 12-07 | B | T | 10/12 | 12-05, 12-06, 01-09 | T 0.75 | README đủ tên/MSSV, phân công thực tế, cài đặt/chạy/tái tạo E1 trước E2, nguồn dữ liệu HF/Kaggle cho dữ liệu lớn, bảng ánh xạ notebook–Colab–W&B, link tổng W&B. |
| [ ] | 12-08 | B | K | 10/12 | 12-07, 11-09 | K 0.5 | GitHub public, paper PDF trong `paper/`, Report.pdf tại root, đủ source/notebook, dependencies; xác minh không thiếu dữ liệu/artifact cần thiết. |
| [ ] | 12-09 | H | T | 10/12 | 12-08, 12-13 | T 0.5, D 0.5 | Kiểm tra độc lập từ góc nhìn người chấm: link repo/Colab/W&B/data, README instructions, PDF mở được, số liệu thống nhất; sửa lỗi và chạy lại phần ảnh hưởng. |
| [ ] | 12-10 | H | K | 10/12 | 12-09 | K 0.5 | Khóa commit/tag ứng viên sau khi cả ba xác nhận; nếu kết quả đổi, cập nhật CSV/notebook/W&B/PDF trước release. |
| [ ] | 12-11 | B/H | D | 11/12 | 12-10 | K 1, T 1, D 1 | Vấn đáp thử: mỗi người giải thích toàn pipeline, module của người khác, công thức, số liệu, hạn chế và ablation/Cora; chuẩn bị nội dung trình bày (đề bài không bắt buộc slide riêng). |
| [ ] | 12-12 | B | D | 11/12 | 12-14, 12-11 | D 0.5 | Nộp duy nhất public GitHub link trên Moodle trước 20:00 nếu đã mở; lưu xác nhận/giờ/link trong `docs/submission.md`; K/T kiểm tra độc lập. Nếu chưa mở, theo dõi tới hạn 12/12 23:59, không tick khi chưa nộp. Phụ thuộc release cuối 12-14. Nếu còn blocker yêu cầu bắt buộc, báo trung thực và nộp bản tốt nhất đúng hạn theo hướng dẫn giảng viên, không tự tick các task chưa đạt. |
| [ ] | 12-13 | H | K | 10/12 | 12-02, 12-03, 12-04 | K 0.5, T 0.5, D 0.5 | Kiểm thử quy trình tái tạo trên Colab từ runtime sạch theo thứ tự E1→E2, E1→E3 và E4 độc lập; artifacts public, kiểm tra config/run key, bảng xuất lại khớp PDF trong tolerance; ghi log từng notebook và stage clean-run. Không đếm lại vào final. |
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
