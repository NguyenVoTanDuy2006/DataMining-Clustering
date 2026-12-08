# Ma trận Môi trường và Dự báo Thời gian / RAM (`01-10`, `08-06`)

Ngày cập nhật: 2026-12-08 · Phụ trách: Trung (TV2)

---

## 1. Ma trận môi trường (`01-10`)

| Môi trường | Vai trò | Python / Dependency | Phần cứng / Runtime | Đường dẫn & Cách chạy | Người phụ trách | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- |
| **Local dev** | Phát triển module `src/`, chạy `pytest` | Python 3.12.3, `uv sync --locked` (`numpy 2.5.5`, `scipy 1.18.1`, `scikit-learn 1.9.1`, `wandb 0.31.3`) | Linux x86_64, 14 physical / 20 logical cores, 23.19 GB RAM, OpenBLAS/OpenMP 20 threads | Repo root; đường dẫn tương đối (`data/`, `configs/`, `results/`) | Trung, Khang, Duy | Đã khóa lockfile (`uv.lock`) |
| **Benchmark (E1–E4)** | Chạy thực nghiệm chính thức & đo runtime E2 | Giống Local dev (`uv.lock`), chạy tuần tự từ `src/runner.py` | Máy benchmark cố định (cấu hình trên hoặc máy Khang thống nhất cho toàn bộ E1; ghi snapshot `environment` trong mọi JSON) | `uv run python src/runner.py --experiment <E1|E3|E4> --stage final` | Trung (DBLP/E2/E4), Khang (ACM/Wiki/AB3), Duy (AB1/AB2) | Đã chạy 40/220 run (`kmeans`, `sgc_kmeans` trên DBLP & Cora) |
| **Author environment** | Đối chiếu code tác giả (task `09-11`), cô lập khỏi code nhóm | Môi trường tách riêng (không cài TensorFlow vào `.venv` chính) | CPU/GPU tùy máy Khang | Thư mục `/sagsc/` (đã nằm trong `.gitignore`) | Khang | Chờ đối chiếu `09-11` |
| **Google Colab** | Chạy sạch 6 notebook `.ipynb` công khai thay Molab (đã được giảng viên duyệt) | Runtime Colab CPU sạch, cài từ `pyproject.toml` ở commit cố định | Colab CPU mặc định (~12 GB RAM) | 6 file `.ipynb` trên GitHub + link Open in Colab trong `README.md` | Duy (chuyển đổi & 03/05), Khang (01/06), Trung (02/04) | Chờ `02-01` chuyển sang `.ipynb` |
| **Clean clone** | Kiểm thử độc lập trước khi nộp (`12-01`, `12-09`) | Fresh `git clone` + `uv sync --locked` + `uv run pytest` | Máy độc lập sạch cache | Không phụ thuộc đường dẫn cá nhân hay token bí mật | Khang điều phối, Trung/Duy kiểm tra chéo | Dự kiến 10/12 |

---

## 2. Dự báo Thời gian và RAM cho 220–240 Run (`08-06`)

### 2.1. Ước lượng đỉnh RAM (Peak RAM — kiểm tra tránh OOM)
Tính cho `float64` (8 byte/phần tử) trên 4 bộ dữ liệu theo [configs/datasets_manifest.json](../../configs/datasets_manifest.json):

| Dataset | $n$ | $d$ | $k$ | $m = \binom{k+2}{2}$ | Sparse $A, S$ (CSR) | Dense $X, H$ | $Q, \hat Q$ | Đỉnh RAM ước tính |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **ACM** | 3,025 | 1,870 | 3 | 10 | ~0.5 MB | ~90 MB | ~0.5 MB | **< 250 MB** |
| **DBLP** | 4,057 | 334 | 4 | 15 | ~80 MB | ~22 MB | ~1 MB | **< 350 MB** |
| **Wiki** | 2,405 | 4,973 | 17 | 171 | ~0.4 MB | ~192 MB | ~6.6 MB | **< 450 MB** |
| **Cora** | 2,708 | 1,433 | 7 | 36 | ~0.2 MB | ~62 MB | ~1.6 MB | **< 250 MB** |

- **Kết luận RAM**: Đỉnh bộ nhớ mỗi run luôn **dưới 0.5 GB**, an toàn tuyệt đối trên cả máy local (23.19 GB RAM) lẫn Google Colab CPU (~12 GB RAM). Riêng baseline `SC` cần tránh tạo ma trận dense $n \times n$ lớn không cần thiết (dù với $n \le 4{,}057$, một ma trận dense $4057^2 \times 8 \approx 132$ MB vẫn không gây OOM).

### 2.2. Dự báo thời gian chạy từ số liệu thực tế đã đo
Từ 40 run đã đo trên máy chuẩn (DBLP `kmeans`: `2.94 s`, `sgc_kmeans`: `3.35 s`; Cora `kmeans`: `4.25 s`, `sgc_kmeans`: `4.69 s`):

| Nhóm thực nghiệm | Số run | Ước lượng trung bình / run | Tổng thời gian dự kiến |
| --- | ---: | ---: | ---: |
| **E1 — ACM** (4 method × 10 seed) | 40 | ~3–5 s | ~2.5–3.5 phút |
| **E1 — DBLP** (4 method × 10 seed) | 40 | ~3–6 s *(đã xong 20 run trong ~63 s)* | ~2.5–4.0 phút |
| **E1 — Wiki** (4 method × 10 seed, $d=4973, k=17$) | 40 | ~5–12 s | ~4.0–8.0 phút |
| **E3 — Ablations** (ACM + Wiki × 3 biến thể × 10 seed) | 60 *(80 nếu chạy lại Full)* | ~2–5 s | ~2.5–6.0 phút |
| **E4 — Cora** (4 method × 10 seed) | 40 | ~4–5 s *(đã xong 20 run trong ~90 s)* | ~3.0–3.5 phút |
| **Warm-up (1 lượt/cấu hình) + Pilot + Clean-run** | ~30 | ~3–5 s | ~2.0–3.0 phút |
| **Tổng ngân sách máy (kể cả dự phòng 50%)** | **220–240 final + phụ trợ** | — | **~25–40 phút CPU** |

- **Kết luận năng lực máy**: Không có blocker phần cứng (toàn bộ 220–240 run chạy xong dưới 1 giờ trên 1 máy CPU). Blocker hiện tại hoàn toàn là mã nguồn chưa tích hợp (`src/kernel.py`, `src/spectral.py`, `spectral_graph`, `src/model.py`) và tài khoản W&B public.
