# Kết quả thực nghiệm SAGSC

Bảng final của nhóm nằm trong `tables/`. Notebook có output và log kiểm chứng Colab nằm trong `evidence/`. Runner ghi các lượt thử nghiệm cục bộ vào `raw/`. Bắt đầu từ [CSV final](tables/runs_summary.csv) hoặc [bảng số liệu tham chiếu của paper](tables/paper_reference.csv).

## Kết quả final

CSV có **230 lượt final thành công**. Đợt Colab CPU tại SHA `9baadcb` bổ sung E1 Wiki, Full ACM đối chứng, AB1 và AB2. Mười lượt AB3 Wiki chạy lại cùng SHA thay thế các bản ghi Wiki cũ trong bảng final. [Đợt E1/AB1/AB2](evidence/colab_cpu/duy-final/summary.json) · [Đợt AB3 Wiki](evidence/colab_cpu/ab3-wiki-final/summary.json) · [CSV AB3 Wiki trước khi chạy lại](evidence/colab_cpu/ab3-wiki-final/ab3_wiki_previous_sha.csv)

| Thực nghiệm | Kết quả có trong CSV | Còn thiếu |
| --- | --- | --- |
| E1 | 120 lượt trên ACM, DBLP và Wiki | Đủ bốn phương pháp và 10 seed trên từng bộ |
| E2 | Runtime từ 120 lượt E1 | Kiểm tra môi trường trước khi so trực tiếp thời gian giữa các lượt |
| E3 | 20 lượt mỗi biến thể AB1, AB2 và AB3, cùng 10 Full ACM bổ sung | Đủ 10 cặp với Full trên từng bộ cho cả ba biến thể |
| E4 | 40 lượt Cora | Đã đủ bốn phương pháp, mỗi phương pháp 10 seed |

CSV lưu `stage`, `run_key`, checksum dữ liệu, commit, cấu hình, seed và W&B ID theo từng lượt. Đợt 90 lượt mới ghi W&B offline. Các lượt ACM và AB3 từ đợt của Khang cũng có ID offline theo checklist. [CSV final](tables/runs_summary.csv) · [Ghi chú đồng bộ W&B](../docs/checklist_Khang.md)

## Kết quả ghép cặp E3

Chênh lệch là biến thể trừ Full, tính bằng điểm phần trăm và lấy trung bình trên 10 seed ghép cặp cho từng bộ. AB1 bỏ bias cho kết quả dương ở cả ba metric trên ACM. Trên Wiki, NMI tăng nhưng ACC và ARI giảm. AB2 bỏ chuẩn hóa affinity cho chênh lệch trung bình gần 0 ở cả hai bộ. AB3 đổi sang random walk có chênh lệch trung bình nhỏ trên ACM, trong khi cả ba metric đều tăng trên Wiki. Mỗi cặp dùng cùng SHA. Riêng AB3 ACM giữ các cặp gốc ở `da524e0`, còn AB3 Wiki dùng `9baadcb`. [Từng seed](tables/e3_paired_deltas.csv) · [Trung bình và độ lệch chuẩn mẫu](tables/e3_paired_summary.csv) · [Biểu đồ](figures/e3_paired_deltas.png)

## Bằng chứng chạy trên Colab CPU

| Lượt kiểm chứng | Notebook có output | Log và dữ liệu truy vết |
| --- | --- | --- |
| Chạy cả sáu notebook, Python 3.13.18 | [E1](evidence/colab_cpu/run_all/01_main_quality.read.ipynb) · [E2](evidence/colab_cpu/run_all/02_runtime_comparison.read.ipynb) · [AB1](evidence/colab_cpu/run_all/03_kernel_ablation.read.ipynb) · [E4](evidence/colab_cpu/run_all/04_new_dataset.read.ipynb) · [AB2](evidence/colab_cpu/run_all/05_affinity_normalization_ablation.read.ipynb) · [AB3](evidence/colab_cpu/run_all/06_graph_normalization_ablation.read.ipynb) | [Tổng hợp số cell và trạng thái](evidence/colab_cpu/run_all/summary.json) · [Mã nguồn và checksum](evidence/colab_cpu/run_all/source_snapshot.json) |
| Pilot trước khi sửa DL-11 | [AB1](evidence/colab_cpu/run_all/03_kernel_ablation.pilot.ipynb) · [AB2](evidence/colab_cpu/run_all/05_affinity_normalization_ablation.pilot.ipynb) | [JSON từng lượt](evidence/colab_cpu/run_all/pilot_runs/) |
| Kiểm chứng bản sửa Wiki AB1 | [AB1 sau khi sửa](evidence/colab_cpu/wiki_ab1_fix/03_kernel_ablation.pilot.ipynb) | [Tổng hợp và checksum](evidence/colab_cpu/wiki_ab1_fix/summary.json) · [JSON từng lượt](evidence/colab_cpu/wiki_ab1_fix/pilot_runs/) |
| Kiểm tra ghép Full và AB3 | [AB3 có kiểm tra cấu hình](evidence/colab_cpu/ab3_pairing/06_graph_normalization_ablation.checked.ipynb) | [Kết quả 10 cặp ACM và 6 ca sai cấu hình hoặc nguồn](evidence/colab_cpu/ab3_pairing/checks.json) |

Trong lượt kiểm chứng đầu, AB1 seed 0 chạy được trên ACM và lỗi degree gần 0 trên Wiki. AB2 chạy được trên cả hai bộ. Sau bản sửa DL-11, cả cặp Full và AB1 đều chạy thành công trên ACM và Wiki với seed 0. Các số đo này thuộc stage `pilot`. [Log trước khi sửa](evidence/colab_cpu/run_all/summary.json) · [Log sau khi sửa](evidence/colab_cpu/wiki_ab1_fix/summary.json)

Để chạy lại, mở notebook nguồn và đặt `repo_root` trỏ đến checkout của bạn. Các bản có output ghi lại đường dẫn của phiên Colab đã chạy. [Notebook nguồn](../notebooks/ipynb/) · [Hướng dẫn Colab](../README.md#thực-nghiệm-và-liên-kết-công-khai)
