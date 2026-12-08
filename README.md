# Team Project — Clustering with Applications

Đồ án tái hiện paper **Scalable Attributed-Graph Subspace Clustering (SAGSC)**, AAAI 2023.

## Thành viên

| Thành viên | MSSV | Phần việc chính |
| --- | --- | --- |
| Le Phuc Khang | 24127180 | Graph smoothing, SVD, model và chất lượng phân cụm |
| Nguyen Thanh Trung | 24127257 | Dữ liệu, metrics, tracking, runtime và dataset mới |
| Nguyen Vo Tan Duy | 24127159 | Kernel, spectral embedding, baselines, ablation và tích hợp báo cáo |

Chi tiết task, người kiểm tra và hạn nằm trong [kế hoạch thực hiện](docs/plan.md).

## Cấu trúc repo theo kế hoạch

Cây dưới là cấu trúc mục tiêu theo plan. Notebook Colab nằm trong `notebooks/ipynb/`. Bản Marimo nằm trong `notebooks/py/`. Bảng final, notebook đã chạy và log Colab có trong [mục lục kết quả](results/README.md).

```text
paper/paper.pdf
src/                              # data, graph, subspace, kernel, spectral, model,
                                  # baselines, metrics, tracking và runner dùng chung
configs/experiments.json          # ma trận cấu hình thực nghiệm
tests/test_*.py                   # kiểm tra thuật toán, dữ liệu và metrics
notebooks/
├── ipynb/                        # 6 notebook Jupyter/Colab
└── py/                           # 6 notebook Marimo
results/
├── README.md                      # mục lục kết quả và bằng chứng
├── evidence/                      # notebook đã chạy và log kiểm chứng dùng chung
├── raw/                           # kết quả từng run lưu cục bộ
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
uv sync --locked
uv run --locked pytest
```

### Tải dữ liệu và chạy thực nghiệm

`src/data.py` tải dữ liệu công khai vào `data/` và xác minh SHA-256 theo [manifest](configs/datasets_manifest.json).

| Dataset | Nguồn của loader | Nguồn đối chiếu |
| --- | --- | --- |
| ACM, DBLP, Wiki | [Archive SAGSC tại commit `97a6e01`](https://raw.githubusercontent.com/chakib401/SAGSC/97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8/data.zip) | [README của tác giả](https://github.com/chakib401/SAGSC/blob/97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8/README.md) |
| Cora | [Hai tệp Cora trong PyGCN tại commit `1600b5b`](https://github.com/tkipf/pygcn/tree/1600b5b748b3976413d1e307540ccc62605b4d6d/data/cora) | [CoraData v1 trên Kaggle](https://www.kaggle.com/datasets/czy521/coradata), khớp SHA-256 cả hai tệp |

Archive ACM/DBLP/Wiki do tác giả cung cấp có dung lượng khoảng 22 MB. Nhóm dùng bản gốc đã ghim commit vì chưa xác minh được bản khớp checksum trên Hugging Face hoặc Kaggle. Xem [bằng chứng tải, phiên bản và điều khoản phân phối](docs/research/dataset_sources.md).

### Tái tạo E1 và E2

1. Để xem kết quả đã công bố, chạy notebook **01** rồi **02** bằng link **Open in Colab** bên dưới. Hai notebook đọc kết quả E1 từ [bảng run đã lưu](results/tables/runs_summary.csv). E2 tổng hợp thời gian từ 120 lượt E1.
2. Để đo lại E1, chạy lệnh sau trong một checkout riêng từ thư mục gốc của repo. Runner ghi kết quả JSON vào `results/raw/final/` và cập nhật bảng tổng hợp của checkout đó.

   ```bash
   uv run --locked python src/runner.py --experiment E1 --stage final --wandb-mode disabled
   ```

3. Mở notebook **02** với `repo_root` trỏ tới checkout vừa chạy E1. Notebook ưu tiên các JSON E1 có sẵn trong `results/raw/final/`. So sánh thời gian giữa các phương pháp trên cùng một máy và theo [giao thức đo runtime](docs/research/runtime_protocol.md).

Khi đã đăng nhập Weights & Biases (`wandb login`), dùng `--wandb-mode online` hoặc đồng bộ các run offline bằng `uv run wandb sync wandb/offline-run-*`.

Build bản nháp IEEE từ root bằng `(cd report && bash build.sh)`.

## Thực nghiệm và liên kết công khai

Cột **Drive** mở bản notebook đã lưu kết quả. Cột **Colab** mở notebook từ GitHub.

Để chạy lại, chọn **Open in Colab**, kết nối runtime CPU với Python 3.12 trở lên rồi chọn **Runtime → Run all**. Cell đầu tiên tự clone phiên bản dự án đã kiểm chứng vào `/content/DataMining-Clustering` nếu runtime chưa có sẵn checkout. E2 đọc kết quả E1 đã lưu trong repo.

Bản Drive đã chia sẻ lưu đầu ra từ lần chạy kiểm chứng. Để chạy lại từ runtime mới, dùng link **Open in Colab** trong cùng dòng.

| Thực nghiệm | Notebook | Drive | Colab | W&B run |
| --- | --- | --- | --- | --- |
| E1 — Chất lượng trên ACM, DBLP, Wiki | [01_main_quality.ipynb](notebooks/ipynb/01_main_quality.ipynb) | [Xem trên Drive](https://drive.google.com/file/d/1EbBQ8id3UDS5YLS_ODVI7xV8tv-TzJki/view?usp=sharing) | [Open in Colab](https://colab.research.google.com/github/NguyenVoTanDuy2006/DataMining-Clustering/blob/master/notebooks/ipynb/01_main_quality.ipynb) | Đủ **120/120 run** trên [W&B](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) (`experiment=E1`: `E1_acm`, `E1_dblp`, `E1_wiki`) |
| E2 — So sánh thời gian | [02_runtime_comparison.ipynb](notebooks/ipynb/02_runtime_comparison.ipynb) | [Xem trên Drive](https://drive.google.com/file/d/1BeQvfdbv_y5Jx7e7BZJUp-Mx0fg0hrYx/view?usp=sharing) | [Open in Colab](https://colab.research.google.com/github/NguyenVoTanDuy2006/DataMining-Clustering/blob/master/notebooks/ipynb/02_runtime_comparison.ipynb) | Tái dùng **120/120 run E1** (không tạo run giả; lọc `experiment=E1` trên W&B) |
| E3 / AB1 — Bỏ bias kernel | [03_kernel_ablation.ipynb](notebooks/ipynb/03_kernel_ablation.ipynb) | [Xem trên Drive](https://drive.google.com/file/d/19O2SspFAyM9S59UjLkFVYkVzmFF2X1Fq/view?usp=sharing) | [Open in Colab](https://colab.research.google.com/github/NguyenVoTanDuy2006/DataMining-Clustering/blob/master/notebooks/ipynb/03_kernel_ablation.ipynb) | Đủ **20/20 run** trên [W&B](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) (`experiment=E3`, `variant=ab1_no_bias`) |
| E4 — Đánh giá trên Cora | [04_new_dataset.ipynb](notebooks/ipynb/04_new_dataset.ipynb) | [Xem trên Drive](https://drive.google.com/file/d/1bxRvjRyWZ5fMbVRa2jUlSH-3HOlIIPY4/view?usp=sharing) | [Open in Colab](https://colab.research.google.com/github/NguyenVoTanDuy2006/DataMining-Clustering/blob/master/notebooks/ipynb/04_new_dataset.ipynb) | Đủ **40/40 run** trên [W&B](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) (`experiment=E4`, `E4_cora`) |
| E3 / AB2 — Bỏ chuẩn hóa degree affinity | [05_affinity_normalization_ablation.ipynb](notebooks/ipynb/05_affinity_normalization_ablation.ipynb) | [Xem trên Drive](https://drive.google.com/file/d/1TGdWVyfJMIkI213SiYR5tehPYYClTz-e/view?usp=sharing) | [Open in Colab](https://colab.research.google.com/github/NguyenVoTanDuy2006/DataMining-Clustering/blob/master/notebooks/ipynb/05_affinity_normalization_ablation.ipynb) | Đủ **20/20 run** trên [W&B](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) (`experiment=E3`, `variant=ab2_no_affinity_norm`) |
| E3 / AB3 — Symmetric so với random-walk normalization | [06_graph_normalization_ablation.ipynb](notebooks/ipynb/06_graph_normalization_ablation.ipynb) | [Xem trên Drive](https://drive.google.com/file/d/1-p2qCO3RSly6d6NlG3wjycBFss6KkSzm/view?usp=sharing) | [Open in Colab](https://colab.research.google.com/github/NguyenVoTanDuy2006/DataMining-Clustering/blob/master/notebooks/ipynb/06_graph_normalization_ablation.ipynb) | Đủ **20/20 run** trên [W&B](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) (`experiment=E3`, `variant=ab3_random_walk`) |

Phạm vi kế hoạch cập nhật gồm sáu notebook. E3 chạy trên ACM/Wiki, 10 seed cho Full và từng biến thể; Full dùng chung cho ba phép đối chiếu. Audit ngày 08/12 xác nhận đủ **220/220 run final** (230 dòng kèm 10 run đối chứng `E3 acm full`, 0 thiếu, 0 trùng, 0 lỗi, 230/230 `wandb_id`, 0 sai SHA-256) trong [biên bản audit](docs/research/audit_220_runs.md).

**W&B project (public):** [sagsc-clustering-reproduction](https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction) (`entity: lekhangphuc24127180-hcmus`, 230/230 final runs đã đồng bộ).
