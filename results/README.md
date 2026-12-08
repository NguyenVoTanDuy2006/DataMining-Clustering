# Kết quả thực nghiệm SAGSC

Bảng final của nhóm nằm trong `tables/`. Notebook có output và log kiểm chứng Colab nằm trong `evidence/`. Runner ghi các lượt thử nghiệm cục bộ vào `raw/`. Bắt đầu từ [CSV final](tables/runs_summary.csv) hoặc [bảng số liệu tham chiếu của paper](tables/paper_reference.csv).

## Kết quả final

Tại bản mã nguồn `61ad6a3`, CSV có **140 lượt final thành công**. E2 dùng lại kết quả E1 để tính runtime.

| Thực nghiệm | Kết quả có trong CSV | Còn thiếu |
| --- | --- | --- |
| E1 | 40 lượt ACM và 40 lượt DBLP | 40 lượt Wiki |
| E2 | Runtime từ 80 lượt E1 | Runtime Wiki để hoàn thiện so sánh |
| E3 | 10 lượt AB3 ACM và 10 lượt AB3 Wiki | AB1 và AB2 final, cùng Full Wiki để ghép cặp |
| E4 | 40 lượt Cora | Đã đủ bốn phương pháp, mỗi phương pháp 10 seed |

CSV lưu `stage`, `run_key`, checksum dữ liệu, commit, cấu hình, seed và W&B ID theo từng lượt. Các ID mới của ACM và AB3 là ID offline theo ghi nhận của Khang. [CSV final](tables/runs_summary.csv) · [Ghi chú đồng bộ W&B](../docs/checklist_Khang.md)

## Bằng chứng chạy trên Colab CPU

| Lượt kiểm chứng | Notebook có output | Log và dữ liệu truy vết |
| --- | --- | --- |
| Chạy cả sáu notebook, Python 3.13.18 | [E1](evidence/colab_cpu/run_all/01_main_quality.read.ipynb) · [E2](evidence/colab_cpu/run_all/02_runtime_comparison.read.ipynb) · [AB1](evidence/colab_cpu/run_all/03_kernel_ablation.read.ipynb) · [E4](evidence/colab_cpu/run_all/04_new_dataset.read.ipynb) · [AB2](evidence/colab_cpu/run_all/05_affinity_normalization_ablation.read.ipynb) · [AB3](evidence/colab_cpu/run_all/06_graph_normalization_ablation.read.ipynb) | [Tổng hợp số cell và trạng thái](evidence/colab_cpu/run_all/summary.json) · [Mã nguồn và checksum](evidence/colab_cpu/run_all/source_snapshot.json) |
| Pilot trước khi sửa DL-11 | [AB1](evidence/colab_cpu/run_all/03_kernel_ablation.pilot.ipynb) · [AB2](evidence/colab_cpu/run_all/05_affinity_normalization_ablation.pilot.ipynb) | [JSON từng lượt](evidence/colab_cpu/run_all/pilot_runs/) |
| Kiểm chứng bản sửa Wiki AB1 | [AB1 sau khi sửa](evidence/colab_cpu/wiki_ab1_fix/03_kernel_ablation.pilot.ipynb) | [Tổng hợp và checksum](evidence/colab_cpu/wiki_ab1_fix/summary.json) · [JSON từng lượt](evidence/colab_cpu/wiki_ab1_fix/pilot_runs/) |
| Kiểm tra ghép Full và AB3 | [AB3 có kiểm tra cấu hình](evidence/colab_cpu/ab3_pairing/06_graph_normalization_ablation.checked.ipynb) | [Kết quả 10 cặp ACM và 6 ca sai cấu hình hoặc nguồn](evidence/colab_cpu/ab3_pairing/checks.json) |

Trong lượt kiểm chứng đầu, AB1 seed 0 chạy được trên ACM và lỗi degree gần 0 trên Wiki. AB2 chạy được trên cả hai bộ. Sau bản sửa DL-11, cả cặp Full và AB1 đều chạy thành công trên ACM và Wiki với seed 0. Các số đo này thuộc stage `pilot`. [Log trước khi sửa](evidence/colab_cpu/run_all/summary.json) · [Log sau khi sửa](evidence/colab_cpu/wiki_ab1_fix/summary.json)

Để chạy lại, mở notebook nguồn và đặt `repo_root` trỏ đến checkout của bạn. Các bản có output ghi lại đường dẫn của phiên Colab đã chạy. [Notebook nguồn](../notebooks/ipynb/) · [Hướng dẫn Colab](../README.md#thực-nghiệm-và-liên-kết-công-khai)
