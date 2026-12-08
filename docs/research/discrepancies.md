# Sai lệch SAGSC và giới hạn kết luận

## 10-03 — Đối chiếu giả thuyết

| Yếu tố | Bằng chứng | Kết luận |
| --- | --- | --- |
| Nguồn dữ liệu | Wiki có 12.761 cạnh theo quy ước đếm của nhóm, paper ghi 14.001. Các lượt code tác giả và nhóm ghép theo checksum. | Khác biệt nguồn so với paper chưa xác minh. Hai pipeline chạy trên cùng file vẫn cho kết quả khác nhau. |
| Tiền xử lý | Chẩn đoán E1 với ba seed cho thấy chuẩn hóa L2 trước K-Means tăng ACC từ 66,5 lên 71,7 trên ACM và từ 38,7 lên 56,4 trên DBLP. | Chuẩn hóa này giải thích một phần chênh lệch của baseline. Chưa tách riêng ảnh hưởng TF-IDF và centering trong SAGSC. |
| Propagation power | Thử các giá trị p trong notebook E1 ở seed 0 cho ACM/DBLP. Điểm tốt nhất vẫn khoảng 83,1 và 89,5 ACC. | Trong phạm vi đã thử, chọn p theo nhãn chưa khôi phục mức paper. Chưa xác minh cho Wiki và các seed khác. |
| SVD, K-Means và phiên bản | Code tác giả dùng randomized SVD và 10 lần khởi tạo K-Means. Nhóm dùng PROPACK/economy SVD và 20 lần khởi tạo. Môi trường TensorFlow và SciPy khác nhau. | So sánh ghép cặp thay nhiều yếu tố cùng lúc. Chưa đo riêng tác động của solver, số lần khởi tạo hoặc phiên bản thư viện. |
| Kernel và chuẩn hóa | E3 ghép 10 seed trên từng bộ. AB1 tăng cả ba metric trên ACM nhưng có kết quả trái chiều trên Wiki. AB2 có chênh lệch trung bình nhỏ. AB3 Wiki tăng 6,08 điểm ACC và 9,07 điểm ARI. | Tác động phụ thuộc dataset và cấu hình. Các ablation hiện có chưa giải thích toàn bộ khoảng cách với paper. |
| Seed | Code tác giả cao hơn bản nhóm ở cả 9 tổ hợp dataset/metric. Độ dao động lớn hơn trên Wiki, còn ACM/DBLP ổn định hơn. | Cùng seed ID giúp ghép theo giao thức. Các solver có thể sinh khởi tạo khác nhau và chưa được kiểm soát độc lập. |

Nguồn: [E1](../../results/tables/e1_quality_comparison.csv), [đối chiếu code tác giả](../../results/evidence/author-code/README.md), [notebook chẩn đoán](../../notebooks/ipynb/01_main_quality.ipynb), [E3](../../results/tables/e3_paired_summary.csv).

## 10-08 — Kết luận và bằng chứng

| Kết luận | Bằng chứng và giới hạn |
| --- | --- |
| Chất lượng cao trên ACM và DBLP trong tập phương pháp được kiểm tra | E1 cho thấy SAGSC đứng đầu ba metric trên ACM và DBLP. SAGSC cũng đứng đầu trên Wiki, nhưng cách xa mức paper. So với Table 3, SAGSC còn thấp hơn trên cả ba bộ. |
| Lợi thế tốc độ tùy đối thủ và dataset | E2 cho thấy lợi thế lớn trước hai baseline dùng đặc trưng trên ACM/Wiki. K-Means nhanh hơn SAGSC trên DBLP và SC(A) nhanh hơn trên Wiki. Chỉ diễn giải so sánh trong cùng dataset và môi trường đo. |
| Tiết kiệm lưu trữ affinity có cơ sở từ cấu trúc thuật toán | Phương pháp dùng thừa số n × m thay ma trận affinity n × n, với m tăng theo k bình phương. E2 không đo đường cong bộ nhớ hoặc thời gian khi tăng n hay k. |
| Hiệu quả của các thành phần thay đổi theo dataset | E3 có 60 cặp, nhưng chỉ trên ACM/Wiki. AB3 đáng kể hơn trên Wiki trong phạm vi đo, còn AB2 có chênh lệch trung bình nhỏ. |
| Cora bổ sung bằng chứng trên một đồ thị trích dẫn khác | E4 có 40 lượt. SAGSC dẫn đầu chất lượng, SC(A) nhanh nhất. Một bộ dữ liệu bổ sung chưa kiểm chứng khả năng tổng quát sang đồ thị dị đồng hoặc dữ liệu quy mô lớn. |

Nguồn: [E1](../../results/tables/e1_quality_comparison.csv), [E2](../../results/tables/e2_runtime_summary.csv), [E3](../../results/tables/e3_paired_summary.csv), [E4](../../results/tables/locked_all_results.csv).
