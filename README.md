# Team Project — Clustering with Applications

Đồ án tái hiện paper **Scalable Attributed-Graph Subspace Clustering (SAGSC)**, AAAI 2023.

## Thành viên

| Thành viên | MSSV | Phần việc chính |
| --- | --- | --- |
| Khang | Chưa điền | Graph smoothing, SVD, model và chất lượng phân cụm |
| Trung | Chưa điền | Dữ liệu, metrics, tracking, runtime và dataset mới |
| Duy | Chưa điền | Kernel, spectral embedding, baselines, ablation và tích hợp báo cáo |

Điền MSSV thật cho Khang, Trung và Duy trước khi public repository. Chi tiết task, người kiểm tra và hạn nằm trong [kế hoạch thực hiện](docs/plan.md).

## Cấu trúc repo theo kế hoạch

Cây dưới là cấu trúc mục tiêu theo plan. Sáu notebook Colab nằm trong `notebooks/`. E2 và E4 đọc kết quả hiện có. E1 và ba ablation giữ khung từ bản nguồn.

```text
paper/paper.pdf
src/                              # data, graph, subspace, kernel, spectral, model,
                                  # baselines, metrics, tracking và runner dùng chung
configs/experiments.json          # ma trận cấu hình thực nghiệm
tests/test_*.py                   # kiểm tra thuật toán, dữ liệu và metrics
notebooks/
├── 01_main_quality.ipynb
├── 02_runtime_comparison.ipynb
├── 03_kernel_ablation.ipynb
├── 04_new_dataset.ipynb
├── 05_affinity_normalization_ablation.ipynb
└── 06_graph_normalization_ablation.ipynb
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

- [Đề bài và rubric](docs/requirement.md)
- [Kế hoạch ba thành viên](docs/plan.md)
- [Master Checklist và tiến độ](docs/checklist.md)
- [Trạng thái đăng ký và phạm vi thực nghiệm](docs/research/registration.md)
- [Thiết kế ba ablation E3: bias, affinity normalization, graph normalization](docs/research/ablation_study-research.md)
- [Tóm tắt SAGSC, ký hiệu và phương pháp](docs/T%C3%B3m%20t%E1%BA%AFt%20b%C3%A0i%20b%C3%A1o%20SAGSC.md)
- [Paper gốc trên AAAI](https://doi.org/10.1609/aaai.v37i6.25918)
- [Repository tác giả](https://github.com/chakib401/SAGSC) — chỉ dùng để đối chiếu. Bản checkout và dữ liệu địa phương nằm trong `sagsc/`, được loại khỏi repository nhóm.

## Cài đặt và chạy

Yêu cầu Python 3.12 và `uv`.

```bash
uv sync
uv run pytest
```

### Tải dữ liệu và chạy thực nghiệm

Dữ liệu lớn không lưu trong Git; `src/data.py` tự động tải từ nguồn công khai đã ghim commit và xác minh SHA-256 theo [configs/datasets_manifest.json](configs/datasets_manifest.json) (ACM/DBLP/Wiki từ archive SAGSC; Cora từ mirror LINQS/pygcn).

```bash
# Chạy baseline của Trung trên DBLP (E1) và Cora (E4)
uv run python src/runner.py --experiment E1 --datasets dblp --methods kmeans sgc_kmeans --stage final --wandb-mode offline
uv run python src/runner.py --experiment E4 --datasets cora --methods kmeans sgc_kmeans --stage final --wandb-mode offline
```

Khi đã đăng nhập Weights & Biases (`wandb login`), dùng `--wandb-mode online` hoặc đồng bộ các run offline bằng `uv run wandb sync wandb/offline-run-*`.

Build bản nháp IEEE từ root bằng `(cd report && bash build.sh)`.

## Thực nghiệm và liên kết công khai

Xem [kế hoạch chuyển sang Colab](docs/plan.md#chuyển-notebook-sang-colab--cập-nhật-0812) để biết cách tái tạo môi trường và nghiệm thu. Mở file `.ipynb` trên Colab. Clone hoặc giải nén checkout đã ghim commit vào `/content/DataMining-Clustering`, hoặc sửa `repo_root` trong cell setup. Giữ mã nguồn, config và CSV từ cùng commit rồi chọn **Run all** trên runtime Python 3.12 trở lên. E2 đọc kết quả E1 đã lưu trong repo.

| Thực nghiệm | Notebook | Colab | W&B run |
| --- | --- | --- | --- |
| E1 — Chất lượng trên ACM, DBLP, Wiki | [01_main_quality.ipynb](notebooks/01_main_quality.ipynb) | Chưa có link | Đã hoàn tất 40/40 run DBLP (`kmeans`, `sc`, `sgc_kmeans`, `sagsc`) trên W&B; chờ ACM & Wiki |
| E2 — So sánh thời gian | [02_runtime_comparison.ipynb](notebooks/02_runtime_comparison.ipynb) | Chưa có link | Tái dùng E1 (đã có 40/120 run có `wandb_id`) |
| E3 / AB1 — Bỏ bias kernel | [03_kernel_ablation.ipynb](notebooks/03_kernel_ablation.ipynb) | Chưa có link | Chưa chạy |
| E4 — Đánh giá trên Cora | [04_new_dataset.ipynb](notebooks/04_new_dataset.ipynb) | Chưa có link | Đã hoàn tất 40/40 run Cora (`kmeans`, `sc`, `sgc_kmeans`, `sagsc`) trên W&B |
| E3 / AB2 — Bỏ chuẩn hóa degree affinity | [05_affinity_normalization_ablation.ipynb](notebooks/05_affinity_normalization_ablation.ipynb) | Chưa có link | Chưa chạy |
| E3 / AB3 — Symmetric so với random-walk normalization | [06_graph_normalization_ablation.ipynb](notebooks/06_graph_normalization_ablation.ipynb) | Chưa có link | Chưa chạy |

Phạm vi kế hoạch cập nhật gồm sáu notebook. E3 chạy trên ACM/Wiki, 10 seed cho Full và từng biến thể; Full dùng chung cho ba phép đối chiếu. Tổng dự kiến **220 run riêng biệt** cho E1/E3/E4 nếu tái sử dụng hợp lệ 20 run Full E1, hoặc **240 run** nếu phải chạy lại đối chứng; E2 phân tích runtime từ E1. Pilot, warm-up và các lần kiểm tra chạy lại tính riêng. Trạng thái xác nhận của cả nhóm nằm trong hồ sơ đăng ký.

**W&B project:** [sagsc-clustering-reproduction](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) (`entity: lekhangphuc24127180-hcmus`).
