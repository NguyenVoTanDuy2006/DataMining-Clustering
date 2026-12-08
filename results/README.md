# Kết quả thực nghiệm SAGSC

Bảng final của nhóm nằm trong `tables/`. Notebook có output và log kiểm chứng Colab nằm trong `evidence/`. Runner ghi các lượt thử nghiệm cục bộ vào `raw/`. Bắt đầu từ [CSV final](tables/runs_summary.csv) hoặc [bảng số liệu tham chiếu của paper](tables/paper_reference.csv).

## Tra bằng chứng theo sản phẩm

| Sản phẩm | Vị trí | Task |
| --- | --- | --- |
| E1 theo dataset | [ACM](evidence/e1/acm/) · [DBLP](evidence/e1/dblp/) · [Wiki](evidence/e1/wiki/) | 09-01, 09-02, 09-03 |
| E1 so với Table 3 | [Bảng đối chiếu](evidence/analysis/e1-table3/) | 09-04 |
| E3 theo biến thể | [AB1](evidence/e3/ab1/) · [AB2](evidence/e3/ab2/) · [AB3 Wiki](evidence/e3/ab3/) | 09-06, 09-07, 09-08 |
| Full đối chứng | [Full ACM](evidence/e3/full-controls/acm/) · [Full Wiki trong E1](evidence/e1/wiki/) · [Xác minh đối chứng](evidence/validation/full-controls/) | 09-09 |
| Code tác giả | [CSV, môi trường và lệnh tái tạo](evidence/author-code/README.md) | 08-08, 09-11, 09-13 |
| Kiểm chứng | [Colab](evidence/validation/colab/) · [Sửa lỗi Wiki AB1](evidence/validation/wiki-ab1-fix/) · [Ghép cặp AB3](evidence/validation/ab3-pairing/) | 02-07, 07-06, 09-08 |

`evidence/provenance/` giữ metadata và bản xuất gốc dùng chung cho nhiều sản phẩm để truy vết. Khi tra kết quả, bắt đầu từ thư mục theo dataset hoặc biến thể ở trên. Các snapshot có thể ghi đường dẫn của máy và phiên chạy gốc.

## Kết quả final

CSV có **230 lượt final thành công**. Đợt Colab CPU tại SHA `9baadcb` bổ sung E1 Wiki, Full ACM đối chứng, AB1 và AB2. Mười lượt AB3 Wiki chạy lại cùng SHA thay thế các bản ghi Wiki cũ trong bảng final. [Đợt E1/AB1/AB2](evidence/provenance/wiki-ablation-colab.json) · [Đợt AB3 Wiki](evidence/e3/ab3/summary.json) · [CSV AB3 Wiki trước khi chạy lại](evidence/e3/ab3/ab3_wiki_previous_sha.csv)

| Thực nghiệm | Kết quả có trong CSV | Còn thiếu |
| --- | --- | --- |
| E1 | 120 lượt trên ACM, DBLP và Wiki | Đủ bốn phương pháp và 10 seed trên từng bộ |
| E2 | Runtime từ 120 lượt E1 | Kiểm tra môi trường trước khi so trực tiếp thời gian giữa các lượt |
| E3 | 20 lượt mỗi biến thể AB1, AB2 và AB3, cùng 10 Full ACM bổ sung | Đủ 10 cặp với Full trên từng bộ cho cả ba biến thể |
| E4 | 40 lượt Cora | Đã đủ bốn phương pháp, mỗi phương pháp 10 seed |

CSV lưu `stage`, `run_key`, checksum dữ liệu, commit, cấu hình, seed và W&B ID theo từng lượt. Đợt 90 lượt mới ghi W&B offline. Các lượt ACM và AB3 từ đợt của Khang cũng có ID offline. [CSV final](tables/runs_summary.csv)

## Kết quả ghép cặp E3

Các notebook E3 đọc khóa cặp và commit từ `tables/e3_paired_deltas.csv`.
AB1/AB2 dùng Full ACM bổ sung trong bảng final. AB3 dùng
[10 lượt Full ACM gốc](evidence/e3/full-controls/acm/ab3_legacy_full.csv),
được trích theo khóa và commit từ bản CSV tại `dc0973a`. Lượt E1 ACM
chạy lại có thể trùng khóa với lượt gốc nhưng commit khác. File lịch sử
này chỉ dùng để tái tạo cặp AB3, và nằm ngoài bảng đếm run final.

Chênh lệch là biến thể trừ Full, tính bằng điểm phần trăm và lấy trung bình trên 10 seed ghép cặp cho từng bộ. AB1 bỏ bias cho kết quả dương ở cả ba metric trên ACM. Trên Wiki, NMI tăng nhưng ACC và ARI giảm. AB2 bỏ chuẩn hóa affinity cho chênh lệch trung bình gần 0 ở cả hai bộ. AB3 đổi sang random walk có chênh lệch trung bình nhỏ trên ACM, trong khi cả ba metric đều tăng trên Wiki. Mỗi cặp dùng cùng SHA. Riêng AB3 ACM giữ các cặp gốc ở `da524e0`, còn AB3 Wiki dùng `9baadcb`. [Từng seed](tables/e3_paired_deltas.csv) · [Trung bình và độ lệch chuẩn mẫu](tables/e3_paired_summary.csv) · [Biểu đồ](figures/e3_paired_deltas.png)

## Bằng chứng chạy trên Colab CPU

| Lượt kiểm chứng | Notebook có output | Log và dữ liệu truy vết |
| --- | --- | --- |
| Chạy cả sáu notebook, Python 3.13.18 | [E1](evidence/validation/colab/01_main_quality.read.ipynb) · [E2](evidence/validation/colab/02_runtime_comparison.read.ipynb) · [AB1](evidence/validation/colab/03_kernel_ablation.read.ipynb) · [E4](evidence/validation/colab/04_new_dataset.read.ipynb) · [AB2](evidence/validation/colab/05_affinity_normalization_ablation.read.ipynb) · [AB3](evidence/validation/colab/06_graph_normalization_ablation.read.ipynb) | [Tổng hợp số cell và trạng thái](evidence/validation/colab/summary.json) · [Mã nguồn và checksum](evidence/validation/colab/source_snapshot.json) |
| Pilot trước khi sửa DL-11 | [AB1](evidence/validation/colab/03_kernel_ablation.pilot.ipynb) · [AB2](evidence/validation/colab/05_affinity_normalization_ablation.pilot.ipynb) | [JSON từng lượt](evidence/validation/colab/pilot_runs/) |
| Kiểm chứng bản sửa Wiki AB1 | [AB1 sau khi sửa](evidence/validation/wiki-ab1-fix/03_kernel_ablation.pilot.ipynb) | [Tổng hợp và checksum](evidence/validation/wiki-ab1-fix/summary.json) · [JSON từng lượt](evidence/validation/wiki-ab1-fix/pilot_runs/) |
| Kiểm tra ghép Full và AB3 | [AB3 có kiểm tra cấu hình](evidence/validation/ab3-pairing/06_graph_normalization_ablation.checked.ipynb) | [Kết quả 10 cặp ACM và 6 ca sai cấu hình hoặc nguồn](evidence/validation/ab3-pairing/checks.json) |

Trong lượt kiểm chứng đầu, AB1 seed 0 chạy được trên ACM và lỗi degree gần 0 trên Wiki. AB2 chạy được trên cả hai bộ. Sau bản sửa DL-11, cả cặp Full và AB1 đều chạy thành công trên ACM và Wiki với seed 0. Các số đo này thuộc stage `pilot`. [Log trước khi sửa](evidence/validation/colab/summary.json) · [Log sau khi sửa](evidence/validation/wiki-ab1-fix/summary.json)

Để chạy lại, mở notebook nguồn và đặt `repo_root` trỏ đến checkout của bạn. Các bản có output ghi lại đường dẫn của phiên Colab đã chạy. [Notebook nguồn](../notebooks/ipynb/) · [Hướng dẫn Colab](../README.md#thực-nghiệm-và-liên-kết-công-khai)
