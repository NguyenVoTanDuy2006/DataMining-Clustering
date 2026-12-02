# Team Project — Clustering with Applications

Đồ án tái hiện paper **Scalable Attributed-Graph Subspace Clustering (SAGSC)**, AAAI 2023.

## Thành viên

| Thành viên | MSSV | Phần việc chính |
| --- | --- | --- |
| Khang | Chưa điền | Graph smoothing, SVD, model và chất lượng phân cụm |
| Trung | Chưa điền | Dữ liệu, metrics, tracking, runtime và dataset mới |
| Duy | Chưa điền | Kernel, spectral embedding, baselines, ablation và tích hợp báo cáo |

Điền MSSV thật cho Khang, Trung và Duy trước khi public repository. Chi tiết task, người kiểm tra và hạn nằm trong [kế hoạch thực hiện](docs/clustering_plan.md).

## Bố cục

| Đường dẫn | Nội dung |
| --- | --- |
| `src/teamproject_clustering/` | Mã nguồn thuật toán và tiện ích dùng chung |
| `tests/` | Kiểm tra thuật toán, dữ liệu và metrics |
| `notebooks/` | Mỗi thực nghiệm là một marimo notebook độc lập |
| `configs/` | Cấu hình tái lập cho E1–E4 |
| `results/raw/` | Kết quả từng run, W&B run ID; file kết quả sinh ra không commit |
| `results/tables/`, `results/figures/` | Bảng số liệu và hình do nhóm tạo |
| `paper/paper.pdf` | PDF paper gốc |
| `report/` | Nguồn báo cáo IEEE |
| `Report.pdf` | Báo cáo hoàn chỉnh, đặt ở root trước khi nộp |
| `docs/` | Đề bài, kế hoạch, tóm tắt paper, biên bản và ghi chú nghiên cứu |

## Tài liệu dự án

- [Đề bài và rubric](docs/clustering-paper.md)
- [Kế hoạch ba thành viên](docs/clustering_plan.md)
- [Trạng thái đăng ký và phạm vi thực nghiệm](docs/research/registration.md)
- [Thiết kế ba ablation E3: bias, affinity normalization, graph normalization](docs/research/ablation_study-research.md)
- [Tóm tắt SAGSC, ký hiệu và phương pháp](docs/%23%20T%C3%B3m%20t%E1%BA%AFt%20b%C3%A0i%20b%C3%A1o%20SAGSC.md)
- [Paper gốc trên AAAI](https://doi.org/10.1609/aaai.v37i6.25918)
- [Repository tác giả](https://github.com/chakib401/SAGSC) — chỉ dùng để đối chiếu. Bản checkout và dữ liệu địa phương nằm trong `sagsc/`, được loại khỏi repository nhóm.

## Cài đặt và chạy

Yêu cầu Python 3.12 và `uv`.

```bash
uv sync
uv run teamproject-clustering
```

Các lệnh thực nghiệm, dependencies và hướng dẫn tải dữ liệu sẽ được bổ sung cùng notebook tương ứng. Dataset lớn được tải từ nguồn công khai theo hướng dẫn trong notebook/README, không lưu trực tiếp trong Git.

## Thực nghiệm và liên kết công khai

| Thực nghiệm | Notebook | Molab | W&B run |
| --- | --- | --- | --- |
| E1 — Chất lượng trên ACM, DBLP, Wiki | `notebooks/01_main_quality.py` | Chưa publish | Chưa chạy |
| E2 — So sánh thời gian | `notebooks/02_runtime_comparison.py` | Chưa publish | Chưa chạy |
| E3 / AB1 — Bỏ bias kernel | `notebooks/03_kernel_ablation.py` | Chưa publish | Chưa chạy |
| E4 — Đánh giá trên Cora | `notebooks/04_new_dataset.py` | Chưa publish | Chưa chạy |
| E3 / AB2 — Bỏ chuẩn hóa degree affinity | `notebooks/05_affinity_normalization_ablation.py` | Chưa publish | Chưa chạy |
| E3 / AB3 — Symmetric so với random-walk normalization | `notebooks/06_graph_normalization_ablation.py` | Chưa publish | Chưa chạy |

Phạm vi kế hoạch cập nhật gồm sáu notebook. E3 chạy trên ACM/Wiki, 10 seed cho Full và từng biến thể; Full dùng chung cho ba phép đối chiếu. Tổng dự kiến **220 run riêng biệt** cho E1/E3/E4 nếu tái sử dụng hợp lệ 20 run Full E1, hoặc **240 run** nếu phải chạy lại đối chứng; E2 phân tích runtime từ E1. Pilot, warm-up và các lần kiểm tra chạy lại tính riêng. Trạng thái xác nhận của cả nhóm nằm trong hồ sơ đăng ký.

**W&B project:** Chưa tạo.
