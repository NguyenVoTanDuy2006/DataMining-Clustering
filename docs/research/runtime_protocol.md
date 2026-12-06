# Giao thức đo Runtime và Tái lập Thực nghiệm (`08-05`, `08-06`)

Ngày khóa: 2026-12-07 · Phụ trách: Trung (TV2)

## 1. Ranh giới bộ đếm thời gian (Timer Boundary)
- Sử dụng `time.perf_counter()` trong `src/runner.py`.
- **Bao gồm**: toàn bộ phép tính thuật toán từ `DatasetBundle` đã nằm sẵn trong RAM (adjacency CSR `float64`, features dense `float64`) đến khi trả về mảng nhãn cụm `labels`.
  - `kmeans`: `KMeans.fit_predict(X)` (`n_init=20`, `k-means++`, `lloyd`).
  - `sgc_kmeans`: `propagate_features(A, X, p)` + `KMeans.fit_predict(H)`.
  - `sc`: spectral clustering trên `A`.
  - `sagsc`: `propagate_features` → `fit_subspace` → `feature_map` + `affinity_degree` → `spectral_embedding` → `KMeans`.
- **Loại trừ**: tải/giải nén/đọc tệp từ đĩa, kiểm tra SHA-256, tính độ đo (`ACC`/`NMI`/`ARI`), ghi JSON/CSV và đồng bộ W&B.

## 2. Chính sách Warm-up, Tuần tự và Cô lập Stage
- Trước vòng lặp 10 seed chính thức của mỗi cặp `(dataset, method, variant)`, chạy **1 lượt warm-up** (không lưu vào `results/raw/final/`) để ổn định cache BLAS/NumPy/SciPy.
- Chạy **tuần tự** từng run, không chạy song song nhiều tiến trình nặng trên cùng máy khi đo benchmark E1/E2.
- Tách thư mục theo stage: `results/raw/pilot/` và `results/raw/final/`. Chỉ các bản ghi `stage == "final"` và `status == "succeeded"` mới được tính vào bảng kết quả chính thức.

## 3. Ghi nhận Môi trường và Giới hạn so sánh với Paper (Table 5)
- Mọi run tự động lưu snapshot `environment` gồm: phiên bản Python/NumPy/SciPy/scikit-learn, thông tin CPU vật lý/logic, tổng RAM, cấu hình `threadpoolctl` (BLAS/OpenMP threads) và Git commit hash.
- **Khác biệt bắt buộc phải nêu ở E2**:
  1. Paper chạy trên **TensorFlow + GPU 12 GB + RAM 12 GB**; nhóm chạy trên **CPU** bằng Python/NumPy/SciPy/scikit-learn.
  2. Paper phân tích độ phức tạp theo **randomized SVD**; cài đặt của nhóm dùng **SciPy PROPACK** cho `fit_subspace` và **NumPy economy SVD** cho `spectral_embedding`.
  3. Do đó E2 đối chiếu **tỉ lệ tăng tốc và thứ hạng tương đối** giữa 4 phương pháp trên cùng máy của nhóm, kèm bảng đối chiếu tham khảo từ Table 5 của paper.
