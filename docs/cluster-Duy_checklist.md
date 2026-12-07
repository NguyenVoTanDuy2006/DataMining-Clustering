# Checklist công việc — Duy

**Phạm vi:** Các việc Duy phụ trách, việc review chéo và các mốc nghiệm thu theo `docs/clustering_plan.md`.

**Hoàn thành nội bộ:** 01/12/2026. **Hạn chính thức:** 12/12/2026, 23:59.

Đánh dấu `[x]` khi đầu ra có thật và đạt tiêu chí nghiệm thu. Ghi link file, commit, test, W&B run hoặc biên bản làm bằng chứng.

## Cập nhật 08/12 — Google Colab

Các mục Marimo/Molab trong lịch cũ bên dưới là mốc lịch sử. Áp dụng lịch Colab trong [kế hoạch hiện hành](clustering_plan.md#chuyển-notebook-sang-colab--cập-nhật-0812) và Master Checklist cho phần notebook còn lại.

- [ ] **08/12 — 02-01:** Chuyển sáu notebook sang `.ipynb` và thêm cell setup.
- [x] **08/12 — 02-03:** Tạm tick smoke notebook E1 trên Colab theo giả định của Duy. Bổ sung commit, URL và log khi có.
- [ ] **09/12 — 02-07:** Xác minh Colab tải được dữ liệu và kết quả thực nghiệm, gồm nguồn E1 cho E2 và đối chứng Full của E3.
- [ ] **10/12 — 12-04, 12-05, 12-13:** Run all notebook 03/05 từ runtime sạch, hỗ trợ nghiệm thu sáu notebook và kiểm tra sáu link Open in Colab trong README.

## Việc theo deadline

### 09/11 — Dựng khung báo cáo và notebook

- [ ] **W1-03 — Tạo khung IEEE và notebook thử**
  - Tạo `report/main.tex` với các phần Abstract, Giới thiệu, Phương pháp, Phê bình, Thực nghiệm, Kết luận và References.
  - Tạo khung sáu notebook dự kiến: `01_main_quality.py`, `02_runtime_comparison.py`, `03_kernel_ablation.py`, `04_new_dataset.py`, `05_affinity_normalization_ablation.py`, `06_graph_normalization_ablation.py`; ba ablation E3 nằm ở ba file riêng.
  - Chạy thử một marimo notebook và publish lên Molab.
  - **Nghiệm thu:** PDF khung biên dịch được; notebook thử xem công khai được trên Molab.

### 10/11 — Đọc paper

- [ ] **W1-04 — Nộp ghi chú đọc paper**
  - Đọc toàn bài; ghi input/output, ba bước SAGSC, giải thích một công thức khó, hai câu hỏi còn mở và số trang/mục tương ứng.
  - Lưu thành `docs/research/reading_Duy.md`.
  - **Nghiệm thu:** ghi chú diễn giải bằng lời của Duy và có vị trí trang/mục làm căn cứ.

### 12/11 — Related work và critical analysis

- [ ] **W1-07 — Phân tích LSR, SGC và SAGSC**
  - Với LSR và SGC, ghi ý tưởng, hạn chế và ảnh hưởng của hạn chế đó đến bài toán.
  - Viết ít nhất 3 điểm mạnh, 2 hạn chế, giả định đầu vào và 2 hướng phát triển có căn cứ.
  - Tạo `docs/research/critical_analysis.md`.
  - Thêm paper gốc và ít nhất 5 tài liệu liên quan đã kiểm tra vào `report/references.bib`.
  - **Nghiệm thu:** đủ các mục trên; phân biệt nhận định trong paper với phân tích riêng; nguồn trích dẫn kiểm tra được.

### 13/11 — Review số liệu và nghiệm thu tuần 1

- [ ] **Review W1-09 — Kiểm tra bảng số liệu gốc**
  - Đối chiếu từng giá trị trong `results/tables/paper_reference.csv` với Table 3 và Table 5 của PDF.
  - Kiểm tra dataset, method, metric, mean/std, đơn vị và nguồn bảng/trang.
  - Kiểm tra cấu hình E3 có Full, NoBias, NoAffinityNorm, RandomWalk; từng biến thể chỉ thay một thành phần và có thể ghép cặp theo dataset/seed với Full.
  - **Nghiệm thu:** lưu nhận xét review có trang hoặc link; lỗi thành issue để sửa.
- [ ] **Họp nghiệm thu 13/11, 20:00–21:30**
  - Giải thích pipeline, nêu câu hỏi toán còn mở, xác nhận interface kernel/spectral.
  - **Nghiệm thu:** biên bản `docs/meetings/2026-11-13.md` ghi quyết định và task của Duy.

### 16/11 — Cài kernel và spectral embedding

- [ ] **W2-03 — Viết `kernel.py`, `spectral.py` và test**
  - Cài quadratic feature map có/không bias, degree affinity ngầm, lựa chọn bật/tắt chuẩn hóa affinity và spectral embedding.
  - Trên ví dụ nhỏ, kiểm tra `Q Qᵀ` khớp kernel trực tiếp ở cả hai bias; degree ngầm bằng tổng hàng affinity; chuẩn hóa đúng chiều; AB2 giữ cùng quy tắc chọn vector.
  - Kiểm tra degree bằng 0 và đầu ra NaN/Inf.
  - **Nghiệm thu:** module và test tương ứng có trong repo; test chạy được; shape/kết quả đạt các kiểm tra trên.

### 18/11 — Baseline

- [ ] **W2-06 — Viết `baselines.py`**
  - Cài K-Means trên X, Spectral Clustering trên adjacency, SGC propagation + K-Means.
  - Ghi rõ normalization, k, seed và tham số mỗi baseline.
  - Chạy cả ba baseline trên ACM.
  - **Nghiệm thu:** ba baseline trả về đúng số nhãn cho ACM; config đủ để chạy lại.

### 20/11 — Ghép Phần A và nghiệm thu tuần 2

- [ ] **W2-09 — Ghép bản nháp Phần A, kiểm tra test suite**
  - Ghép Giới thiệu, hai tiền nhiệm, Phương pháp do Khang cung cấp và phê bình của Duy vào PDF.
  - Chạy `uv run pytest tests/`, lưu log và tạo issue cho lỗi còn mở.
  - **Nghiệm thu:** PDF có các nội dung trên; log test và issue lỗi được lưu.
- [ ] **Review chéo code Khang**
  - Đọc `graph.py`, `subspace.py`, `model.py` và test; kiểm tra shape, SVD, propagation và cách ghép với kernel/spectral.
  - Kiểm tra graph có symmetric/random-walk dùng cùng self-loop; model truyền đúng bias và lựa chọn chuẩn hóa affinity cho ba ablation, mặc định vẫn là Full.
  - **Hạn:** trước họp 20/11. **Nghiệm thu:** comment review hoặc issue nêu vị trí, cách tái hiện và điều kiện chấp nhận.
- [ ] **W2-10 — Chuẩn bị và pilot ba ablation E3**
  - Đưa thiết kế trong [ablation_study-research.md](research/ablation_study-research.md) vào ba notebook 03/05/06: câu hỏi, giả thuyết, cấu hình và cách diễn giải kết quả.
  - Sau khi Khang ghép graph/model và Duy hoàn thành kernel/spectral, chạy pilot ACM và Wiki với Full, NoBias, NoAffinityNorm, RandomWalk, ít nhất seed 0/cấu hình.
  - Nhờ Khang kiểm tra mỗi biến thể chỉ thay một thành phần; lưu riêng pilot, xử lý lỗi degree/SVD/NaN trước final.
  - **Nghiệm thu:** ba notebook chạy pilot từ đầu đến cuối, đủ config/metric/W&B; Khang có nhận xét review.
- [ ] **Họp nghiệm thu 20/11, 20:00–21:30**
  - Demo kernel/baseline; giải thích một module do người khác viết; nêu lỗi chặn benchmark.
  - **Nghiệm thu:** quyết định và task của Duy được ghi trong `docs/meetings/2026-11-20.md`.

### 23/11 — Benchmark Wiki

- [ ] **W3-04 — Chạy bốn phương pháp trên Wiki**
  - Chạy SAGSC và ba baseline, k=17, seed 0–9 theo giao thức chung.
  - Kiểm tra embedding, metrics, runtime, config; lưu raw results, W&B run IDs và checksum.
  - **Nghiệm thu:** đủ 40 run final, không chọn seed tốt; mỗi run truy vết được đến config và log.
- [ ] **Review chéo kết quả DBLP của Trung**
  - Kiểm tra đủ 40 run/seed, checksum, config, metrics và quy ước đếm cạnh.
  - **Hạn:** 24/11. **Nghiệm thu:** nhận xét gắn với run hoặc issue cụ thể.

### 25/11 — Ablation E3

- [ ] **W3-07 — Chạy và phân tích AB1–AB3**
  - Chạy ACM ($p=2$) và Wiki ($p=4$), cùng $k$, dữ liệu và seed 0–9 với E1; mỗi biến thể so riêng với Full.
  - AB1: bias $b=1/\sqrt{2}$ so với $b=0$; notebook `03_kernel_ablation.py`.
  - AB2: spectral SVD trên $D_M^{-1/2}Q$ so với trên $Q$; notebook `05_affinity_normalization_ablation.py`.
  - AB3: symmetric so với random-walk graph normalization; notebook `06_graph_normalization_ablation.py`, Khang hỗ trợ graph/model.
  - Dùng lại 20 run Full E1 nếu khớp hoàn toàn và có ID nguồn; chạy thêm 60 run cho ba biến thể. Tổng E3 là 80 run; không nhân ba số run Full dùng chung.
  - Mỗi notebook có bảng ACC/NMI/ARI trung bình ± độ lệch chuẩn, delta ghép cặp theo seed, hình và kết luận, kể cả khi giả thuyết không được ủng hộ.
  - **Nghiệm thu:** ba notebook chạy từ đầu đến cuối, đủ 80 run truy nguồn, Khang review cấu hình và kết luận. Nếu không tái sử dụng được Full E1, chạy thêm 20 đối chứng mới và ghi tổng dự án tăng từ 220 lên 240 run riêng biệt.
- [ ] **Review phân tích sai lệch với Khang và Trung**
  - Kiểm tra bằng chứng về sai lệch Wiki/E3 liên quan kernel, affinity normalization và graph normalization trong `docs/research/discrepancies.md`.
  - **Hạn:** 26/11. **Nghiệm thu:** ghi nhận kết luận có bằng chứng và phần nào cần đánh dấu chưa xác minh.

### 27/11 — Báo cáo và nghiệm thu tuần 3

- [ ] **W3-10 — Nộp phần Giới thiệu, phê bình và E3**
  - Hoàn thiện Giới thiệu/related work/phê bình bằng lời của nhóm.
  - Đưa câu hỏi, giả thuyết, config, bảng/hình và kết luận riêng cho AB1–AB3 vào chương thực nghiệm; không diễn giải ba phép đối chiếu như ba bộ run Full độc lập.
  - Đối chiếu số liệu với notebook/CSV/W&B; ghi lỗi theo trang và người sửa.
  - **Nghiệm thu:** nội dung Duy được ghép vào PDF; có bảng/hình thật; lỗi còn lại có người nhận.
- [ ] **Điều phối họp nghiệm thu 27/11, 20:00–21:30**
  - Trình bày E1–E4, run nguồn, sai lệch và PDF; xin quyết định về run hợp lệ/cần chạy lại; ghi việc sửa cuối.
  - **Nghiệm thu:** biên bản `docs/meetings/2026-11-27.md` chốt số liệu và task cuối.

### 29/11 — Chốt báo cáo và publish notebook

- [ ] **W4-03 — Hoàn thiện IEEE Report**
  - Ghép bản cuối; viết Abstract/Kết luận từ kết quả đã khóa; rà References.
  - Đảm bảo `Report.pdf` ở root, nội dung 10–15 trang (không tính refs/phụ lục), bài gốc + ít nhất 5 tài liệu khác.
  - Rà hình tự vẽ, caption, tham chiếu và công thức đánh số.
  - **Nghiệm thu:** PDF mở được và đạt yêu cầu; nguồn báo cáo nằm trong `report/`.
- [ ] **W4-05 — Publish E3/E4 và kiểm tra nguồn**
  - Publish ba notebook E3 (03/05/06) và E4 (04) lên Molab; kiểm tra link khi không đăng nhập.
  - Kiểm tra `paper/paper.pdf` mở được; thử hướng dẫn tải dữ liệu của Trung.
  - **Nghiệm thu:** bốn URL Molab 03/04/05/06 trong README mở công khai; PDF và nguồn dữ liệu truy cập được.
- [ ] **Review chéo clean run E1/E3 của Khang**
  - Kiểm tra log, lệnh, commit, versions, W&B IDs; mở E1 cùng cả ba notebook E3 và đối chiếu kết quả với bảng; clean run gắn nhãn riêng với run final.
  - **Hạn:** 30/11. **Nghiệm thu:** lỗi có bước tái hiện/người sửa; lưu xác nhận review.

### 30/11 — Rà soát cuối và vấn đáp thử

- [ ] **W4-08 — Rà như người chấm, làm vấn đáp thử**
  - Rà checklist, báo cáo, notebook, README, Molab/W&B và nguồn số liệu.
  - Trả lời 5 câu: toán, code người khác, metric, sai lệch, ablation/Cora.
  - Ghi câu chưa chắc và ôn lại trước họp cuối.
  - **Nghiệm thu:** `docs/research/final_checklist.md` có trạng thái từng mục và kết quả vấn đáp của Duy.
- [ ] **Sửa lỗi báo cáo/link theo review**
  - Nếu lỗi làm đổi số liệu, xác nhận người phụ trách chạy lại và cập nhật CSV/notebook/W&B/PDF đồng bộ.
  - **Hạn:** trước nghiệm thu 01/12. **Nghiệm thu:** issue đóng sau khi reviewer xác nhận.

### 01/12 — Nghiệm thu nội bộ

- [ ] **Họp cuối 20:00–21:30**
  - Demo AB1–AB3 và các notebook Duy publish; giải thích kernel, hai loại normalization, baseline, phần báo cáo và kết luận.
  - Xác nhận lỗi đã sửa, commit/tag nội bộ và checklist chung.
  - **Nghiệm thu:** biên bản `docs/meetings/2026-12-01.md`; trạng thái sản phẩm được ghi đúng thực tế.

### 02–12/12 — Nộp bài và vấn đáp

- [ ] **02/12 — Kiểm tra Moodle và nộp nếu hệ thống mở**
  - Xác nhận quy định/trạng thái. Nếu mở, nộp duy nhất link public GitHub và lưu xác nhận `docs/submission.md`.
  - Nếu chưa mở, ghi trạng thái chờ và ngày kiểm tra lại.
  - **Nghiệm thu:** có biên nhận nộp hoặc trạng thái chờ được ghi rõ.
- [ ] **03–11/12 — Theo dõi Moodle mỗi ngày nếu chưa nộp**
  - Kiểm tra đến khi nộp; mục tiêu nộp trước 11/12. Luyện vấn đáp, chỉ sửa lỗi đã xác định.
  - Nếu thay đổi ảnh hưởng số liệu, chạy lại phần liên quan và đồng bộ CSV/notebook/W&B/PDF.
  - **Nghiệm thu:** link nộp và xác nhận được lưu.
- [ ] **12/12 trước 20:00 — Xác minh trạng thái cuối**
  - Kiểm tra xác nhận Moodle, GitHub public, Report.pdf, paper, Molab và W&B; báo nhóm nếu có lỗi.
  - **Hạn chính thức:** 12/12/2026 lúc 23:59.

## Review chéo các task của Trung

Theo quy tắc trong kế hoạch, Duy review task của Trung. Với mỗi mục, ghi xác nhận hoặc tạo issue có bước tái hiện và người sửa.

- [ ] **09/11 — W1-02:** thử `uv sync`; xác nhận README có các hàng thành viên và W&B run thử được gắn nhãn pilot.
- [ ] **11/11 — W1-06:** tải lại ACM và Cora theo manifest; kiểm tra URL/checksum, shape, nhãn, self-loop và cách đọc dữ liệu.
- [ ] **13/11 — W1-09:** đối chiếu số gốc với Table 3/5; đã liệt kê trong mục review riêng ở trên.
- [ ] **16/11 — W2-02:** kiểm tra loader/preprocessing và metrics; chạy test ACC với hoán vị nhãn, xác nhận nhãn không dùng để học đặc trưng.
- [ ] **17/11 — W2-04:** kiểm tra raw result và W&B run ID khớp nhau; đủ variant, graph/affinity normalization, bias và ID nguồn đối chứng E3; xác nhận API key không nằm trong repo.
- [ ] **19/11 — W2-08:** mở notebook Cora từ đầu đến cuối; xác nhận p=2, k=7, metric và giải thích rõ dùng toàn đồ thị cho clustering.
- [ ] **21/11 — W3-01:** review giao thức timer và cấu hình máy; xác nhận warm-up, điểm bắt đầu/kết thúc, số luồng và điều kiện đo công bằng.
- [ ] **23/11 — W3-03:** review DBLP đủ 40 run, seed 0–9, checksum, config và log.
- [ ] **24/11 — W3-06:** review E2, CSV/biểu đồ và phạm vi so Table 5; xác nhận không tính IO/metric/upload.
- [ ] **25/11 — W3-08:** review Cora đủ 40 run, CSV, notebook và các nhận xét rút ra từ số liệu.
- [ ] **28/11 — W4-02:** đối chiếu mọi số trong PDF với run/CSV/W&B ID và đơn vị.
- [ ] **29/11 — W4-04:** mở công khai link Molab E1/E2 và W&B; kiểm tra README có thành viên/MSSV, hướng dẫn và bảng ánh xạ.
- [ ] **30/11 — W4-07:** kiểm tra Run All E2/E4 trên môi trường sạch; xác nhận E2 chỉ dẫn tái tạo qua E1 và E4 tự chuẩn bị Cora.

## Trách nhiệm chung của Duy

- [ ] Cập nhật tiến độ trước 21:00 mỗi ngày làm việc: việc xong, việc tiếp theo, trở ngại.
- [ ] Mỗi task Done có bằng chứng file/commit/test/W&B và xác nhận review.
- [ ] Hiểu toàn bộ paper và code nhóm để trả lời vấn đáp, không chỉ phần Duy viết.
- [ ] Có commit code trực tiếp, review code người khác, run thực nghiệm và phần báo cáo do Duy viết.
- [ ] Chỉ dùng code tác giả để đối chiếu riêng; không đưa code đó vào implementation của nhóm.

## Nhật ký tiến độ

| Ngày | Task | Trạng thái / bằng chứng | Trở ngại / hỗ trợ cần thiết |
| --- | --- | --- | --- |
|  |  |  |  |
