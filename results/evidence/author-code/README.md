# Đối chiếu code tác giả SAGSC (08-08, 09-11)

Chạy [repo SAGSC của tác giả](https://github.com/chakib401/SAGSC/tree/97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8) tại commit `97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8`. Môi trường riêng dùng Python 3.11.16 và TensorFlow CPU 2.15.1 trên Intel Core i3-1115G4, một luồng TensorFlow intra-op, một luồng inter-op và một luồng BLAS/OpenMP.

## Pilot nguyên bản

Chạy `run.py --dataset=acm --power=2 --runs=1` trong checkout tác giả. CLI này dùng seed mặc định của thư viện. Log của pilot:

```text
acm 2
93.12±0.0 & 74.73±0.0 & 80.55±0.0
0.62±0.0
```

## Tái tạo 30 lượt đối chiếu

Chạy từ root của repo nhóm. Ba file `.mat` lấy trực tiếp từ archive của tác giả. Wrapper kiểm tra SHA-256 của từng file theo manifest và ghép với đúng lượt E1 Full của nhóm.

```bash
project_root="$PWD"
author_checkout=/tmp/sagsc-author-reproduction
git clone https://github.com/chakib401/SAGSC.git "$author_checkout"
git -C "$author_checkout" checkout --detach 97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8
unzip -n "$author_checkout/data.zip" acm.mat dblp.mat wiki.mat -d "$author_checkout/data"
uv venv --python 3.11.16 "$author_checkout/.venv"
uv pip install --python "$author_checkout/.venv/bin/python" --torch-backend=cpu \
  -r "$project_root/results/evidence/author-code/requirements.txt"

export CUDA_VISIBLE_DEVICES=-1
export TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1

(cd "$author_checkout" && .venv/bin/python run.py --dataset=acm --power=2 --runs=1)
"$author_checkout/.venv/bin/python" "$project_root/scripts/compare_author_code.py" \
  --checkout "$author_checkout" --output /tmp/sagsc-author-comparison-results
```

[comparison.csv](comparison.csv) lưu 30 cặp ở stage `author_code`, với mã lượt đối chiếu, mã lượt E1, checksum, commit của hai bên, tham số và ACC/NMI/ARI thang 0–1. [environment.json](environment.json) ghi môi trường và mặc định của thư viện. [requirements.txt](requirements.txt) ghi đầy đủ phiên bản đã cài. Các lượt đối chiếu được lưu riêng với 230 lượt final của nhóm.

Cả hai bên dùng cùng file đầu vào, seed 0–9, `b=1/sqrt(2)`, chuẩn hóa affinity và `(p,k)` lần lượt là ACM (2,3), DBLP (2,4), Wiki (4,17). Wrapper đặt seed trước mỗi lượt rồi gọi các hàm gốc. Hai bộ solver khác nhau nên cùng seed ID không đảm bảo cùng khởi tạo. Code tác giả giữ TF-IDF, chuẩn hóa đồ thị thêm theo hàng, trừ trung bình theo cột sau lan truyền, hai randomized SVD và K-Means với 10 lần khởi tạo mặc định. Bản nhóm dùng đặc trưng thô, lan truyền đối xứng, PROPACK hoặc economy SVD và 20 lần khởi tạo K-Means.

Runtime của code tác giả đo từ lan truyền đến dự đoán, gồm lần TensorFlow dựng graph đầu tiên của từng tập và loại bước tiền xử lý. Môi trường và ranh giới đo khác các lượt E1 của nhóm, nên bảng đối chiếu trong báo cáo chỉ so chất lượng. Các hàng trong CSV ghép theo khóa nguồn và seed để kiểm tra dữ liệu đầu vào, không dùng để suy ra hiệu ứng của từng thay đổi thuật toán.
