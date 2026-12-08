# Đối chiếu bản chạy Colab và báo cáo

- Bản ứng viên dùng mã nguồn và bảng dữ liệu từ `01b5cce`, cộng bản sửa
  chọn đúng đối chứng ablation. Notebook chạy ở chế độ đọc kết quả hoặc
  chẩn đoán. Các lần chạy này không được đếm vào benchmark final.
- E1: notebook 01 chạy đủ 8/8 cell. E2 đọc 120 lượt E1, đủ 10 seed cho
  từng tổ hợp dataset/phương pháp. E4 tải và kiểm tra checksum Cora
  độc lập rồi đọc đủ 40 lượt E4.
- E3: cả ba biến thể có 10 cặp trên ACM và 10 cặp trên Wiki. Khóa lượt
  Full, khóa lượt ablation và delta ACC/NMI/ARI khớp bảng ghép cặp đã
  khóa. Xem [kiểm tra khôi phục cặp](e3-pairing.md).
- Đã đối chiếu 12 dòng E1, 12 dòng E2, 6 dòng E3 và 4 dòng E4 trong
  LaTeX với CSV nguồn theo độ làm tròn được in trong bảng. Trích xuất
  `Report.pdf` xác nhận các giá trị đại diện: E1 Wiki 43,3% ACC,
  E2 ACM K-Means 5,972 giây, AB3 Wiki +6,08 điểm ACC và +9,07 điểm
  ARI, E4 Cora SAGSC 64,9% ACC.
- Bản chạy AB3 đầu tiên hiển thị độ lệch chuẩn tổng thể. Notebook 06
  được đổi sang độ lệch chuẩn mẫu để khớp báo cáo và CSV ghép cặp.
