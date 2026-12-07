# Team Project — Clustering with Applications

Đồ án tái hiện paper **Scalable Attributed-Graph Subspace Clustering (SAGSC)**, AAAI 2023.

## Thành viên

| Thành viên | MSSV | Phần việc chính |
| --- | --- | --- |
| Khang | Chưa điền | Graph smoothing, SVD, model và chất lượng phân cụm |
| Trung | Chưa điền | Dữ liệu, metrics, tracking, runtime và dataset mới |
| Duy | Chưa điền | Kernel, spectral embedding, baselines, ablation và tích hợp báo cáo |

Điền MSSV thật cho Khang, Trung và Duy trước khi public repository. Chi tiết task, người kiểm tra và hạn nằm trong [kế hoạch thực hiện](docs/clustering_plan.md).

## Cấu trúc repo theo kế hoạch

Cây dưới là cấu trúc mục tiêu theo plan. Sáu notebook hiện có khung Marimo; nội dung chạy thực nghiệm, config, test và báo cáo sẽ được bổ sung khi task tương ứng hoàn thành.

```text
paper/paper.pdf
src/                              # data, graph, subspace, kernel, spectral, model,
                                  # baselines, metrics, tracking và runner dùng chung
configs/experiments.json          # ma trận cấu hình thực nghiệm
tests/test_*.py                   # kiểm tra thuật toán, dữ liệu và metrics
notebooks/
├── 01_main_quality.py
├── 02_runtime_comparison.py
├── 03_kernel_ablation.py
├── 04_new_dataset.py
├── 05_affinity_normalization_ablation.py
└── 06_graph_normalization_ablation.py
results/
├── raw/                           # kết quả từng run và provenance; không commit output lớn
├── tables/                        # paper_reference.csv và bảng tổng hợp
└── figures/                       # hình do nhóm tạo
report/                            # LaTeX, references.bib và hình tự vẽ
Report.pdf                         # báo cáo cuối ở root trước khi nộp
docs/
├── research/                      # manifest, đặc tả, quyết định và audit
├── meetings/                      # biên bản
└── submission.md                  # bằng chứng nộp bài
README.md
pyproject.toml
uv.lock
```

## Tài liệu dự án

- [Đề bài và rubric](docs/clustering-paper.md)
- [Kế hoạch ba thành viên](docs/clustering_plan.md)
- [Trạng thái đăng ký và phạm vi thực nghiệm](docs/research/registration.md)
- [Thiết kế ba ablation E3: bias, affinity normalization, graph normalization](docs/research/ablation_study-research.md)
- [Tóm tắt SAGSC, ký hiệu và phương pháp](docs/T%C3%B3m%20t%E1%BA%AFt%20b%C3%A0i%20b%C3%A1o%20SAGSC.md)
- [Paper gốc trên AAAI](https://doi.org/10.1609/aaai.v37i6.25918)
- [Repository tác giả](https://github.com/chakib401/SAGSC) — chỉ dùng để đối chiếu. Bản checkout và dữ liệu địa phương nằm trong `sagsc/`, được loại khỏi repository nhóm.

## Cài đặt và chạy

Yêu cầu Python 3.12 và `uv`.

```bash
uv sync --locked
uv run pytest
```

### Tải dữ liệu và chạy thực nghiệm

Dữ liệu lớn không lưu trong Git; `src/data.py` tự động tải từ nguồn công khai đã ghim commit và xác minh SHA-256 theo [configs/datasets_manifest.json](configs/datasets_manifest.json) (ACM/DBLP/Wiki từ archive SAGSC; Cora từ mirror LINQS/pygcn).

```bash
# Chạy baseline của Trung trên DBLP (E1) và Cora (E4)
uv run python src/runner.py --experiment E1 --datasets dblp --methods kmeans sgc_kmeans --stage final --wandb-mode offline
uv run python src/runner.py --experiment E4 --datasets cora --methods kmeans sgc_kmeans --stage final --wandb-mode offline

# Mở notebook Marimo
uv run marimo edit notebooks/02_runtime_comparison.py
uv run marimo edit notebooks/04_new_dataset.py
```

Khi đã đăng nhập Weights & Biases (`wandb login`), dùng `--wandb-mode online` hoặc đồng bộ các run offline bằng `uv run wandb sync wandb/offline-run-*`.

### Khung báo cáo và notebook E2

Chạy `(cd report && bash build.sh)` từ root để biên dịch bản nháp IEEE. Mỗi chương có file riêng trong `report/sections/`.

E2 cần mã nguồn và artifact của cùng commit. Từ root của checkout đã ghim commit, dùng `uv sync --locked` rồi `uv run marimo edit notebooks/02_runtime_comparison.py`. Notebook đọc các run E1 thành công từ `results/raw/` hoặc CSV `results/tables/runs_summary.csv`, và đọc số đối chiếu từ `results/tables/paper_reference.csv`. Các file CSV cho phép xem E2 mà không cần token W&B.

Theo [kế hoạch chuyển sang Colab](docs/clustering_plan.md#chuyển-notebook-sang-colab--cập-nhật-0812), các file Marimo hiện có là nguồn để chuyển sang `.ipynb`. Các lần chạy notebook tiếp theo dùng Colab. Link Open in Colab sẽ được cập nhật sau khi có file `.ipynb` trên GitHub.

## Thực nghiệm và liên kết công khai

| Thực nghiệm | Notebook | Molab | W&B run |
| --- | --- | --- | --- |
| E1 — Chất lượng trên ACM, DBLP, Wiki | `notebooks/01_main_quality.py` | Chưa publish | Đã chạy 20/40 run DBLP (`kmeans`, `sgc_kmeans`); chờ đồng bộ W&B |
| E2 — So sánh thời gian | `notebooks/02_runtime_comparison.py` | Chưa publish | Tái dùng E1 (hiện có 20/120 run) |
| E3 / AB1 — Bỏ bias kernel | `notebooks/03_kernel_ablation.py` | Chưa publish | Chưa chạy |
| E4 — Đánh giá trên Cora | `notebooks/04_new_dataset.py` | Chưa publish | Đã chạy 20/40 run Cora (`kmeans`, `sgc_kmeans`); chờ đồng bộ W&B |
| E3 / AB2 — Bỏ chuẩn hóa degree affinity | `notebooks/05_affinity_normalization_ablation.py` | Chưa publish | Chưa chạy |
| E3 / AB3 — Symmetric so với random-walk normalization | `notebooks/06_graph_normalization_ablation.py` | Chưa publish | Chưa chạy |

Phạm vi kế hoạch cập nhật gồm sáu notebook. E3 chạy trên ACM/Wiki, 10 seed cho Full và từng biến thể; Full dùng chung cho ba phép đối chiếu. Tổng dự kiến **220 run riêng biệt** cho E1/E3/E4 nếu tái sử dụng hợp lệ 20 run Full E1, hoặc **240 run** nếu phải chạy lại đối chứng; E2 phân tích runtime từ E1. Pilot, warm-up và các lần kiểm tra chạy lại tính riêng. Trạng thái xác nhận của cả nhóm nằm trong hồ sơ đăng ký.

**W&B project:** `hcmus-dm-sagsc` (chưa đồng bộ online — cần `wandb login` và public project).
