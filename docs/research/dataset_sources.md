# Kiểm tra nguồn dữ liệu và quyền phân phối (03-01)

Ngày 08/12/2026. Kết quả thực nghiệm sử dụng đúng các phiên bản đã ghi trong [manifest](../../configs/datasets_manifest.json). Kiểm tra bằng `load_dataset(name, root=..., download=True)` với một thư mục tạm trống và không đăng nhập vào nguồn tải. Cả bốn bộ đều tải, đọc và đối chiếu SHA-256 thành công.

| Dataset | Bản đã kiểm tra | Kích thước tệp sau giải nén | Số node × số đặc trưng |
| --- | --- | ---: | ---: |
| ACM | `acm.mat`, archive SAGSC tại `97a6e01` | 1.457.040 byte | 3.025 × 1.870 |
| DBLP | `dblp.mat`, cùng archive | 60.642.024 byte | 4.057 × 334 |
| Wiki | `wiki.mat`, cùng archive | 4.073.106 byte | 2.405 × 4.973 |
| Cora | `cora.content` và `cora.cites`, PyGCN tại `1600b5b` | 7.893.355 byte | 2.708 × 1.433 |

## Nguồn tải và điều khoản

- **ACM, DBLP và Wiki.** Tác giả SAGSC cung cấp một [archive 22.017.799 byte](https://raw.githubusercontent.com/chakib401/SAGSC/97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8/data.zip) chứa cả ba tệp. Archive, [cây tệp ở commit ghim](https://api.github.com/repos/chakib401/SAGSC/git/trees/97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8?recursive=1) và [README của tác giả](https://github.com/chakib401/SAGSC/blob/97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8/README.md) không nêu điều khoản cho phép nhóm đăng tải lại. Nguồn [HAN](https://github.com/Jhy1993/HAN) nêu cách trích dẫn cho ACM/DBLP. [TADW](https://github.com/thunlp/TADW) cung cấp Wiki dạng văn bản với 19 lớp, trong khi bản SAGSC là MAT với 17 lớp. Các lượt tìm trên [Hugging Face](https://huggingface.co/api/datasets?search=sagsc) và [Kaggle](https://www.kaggle.com/api/v1/datasets/list?search=SAGSC) chưa xác minh được bản khớp SHA-256 của ACM, DBLP hoặc Wiki.
- **Cora.** Hai tệp trong [PyGCN ở commit ghim](https://github.com/tkipf/pygcn/tree/1600b5b748b3976413d1e307540ccc62605b4d6d/data/cora) có cùng SHA-256 với hai tệp trong [CoraData v1 trên Kaggle](https://www.kaggle.com/datasets/czy521/coradata). [Tải v1 trực tiếp](https://www.kaggle.com/api/v1/datasets/download/czy521/coradata?datasetVersionNumber=1) thành công không cần đăng nhập. [Metadata Kaggle](https://www.kaggle.com/api/v1/datasets/view/czy521/coradata) ghi giấy phép là `Unknown`. README dữ liệu của PyGCN ghi nguồn gốc WhizBang và mô tả định dạng. [Giấy phép của PyGCN](https://github.com/tkipf/pygcn/blob/1600b5b748b3976413d1e307540ccc62605b4d6d/LICENCE) nói về phần mềm và tài liệu đi kèm. Chưa xác minh được giấy phép phân phối riêng cho hai tệp Cora.

[Bản Parquet của Cora trên Hugging Face](https://huggingface.co/datasets/gcaillaut/cora/tree/b9353ffd4e93b9b4025f16350b11e4507536bb63) cũng khớp nội dung với bản ghim sau khi đọc hai định dạng. Đối chiếu theo ID cho thấy cả 2.708 node có cùng đặc trưng và nhãn, và cả 5.429 cạnh có hướng khớp trước khi loader gộp thành đồ thị vô hướng.

## Cách lấy dữ liệu trong project

Loader lấy ACM/DBLP/Wiki từ archive của tác giả và lấy Cora từ bản PyGCN đã ghim. CoraData v1 là nguồn Kaggle đối chiếu đã kiểm tra. README liệt kê cả hai nguồn Cora. Mọi tệp tải về được lưu cục bộ dưới `data/` và xác minh checksum theo manifest.

Đề bài yêu cầu Hugging Face hoặc Kaggle đối với dữ liệu lớn và không nêu ngưỡng dung lượng. Với các bản đang dùng, tổng tải trực tiếp từ hai nguồn đã ghim khoảng 29,9 MB. Nhóm dùng liên kết tải hiện có và chưa tự đăng tải lại dữ liệu. Nếu archive SAGSC được xếp vào diện bắt buộc host trên Hugging Face hoặc Kaggle khi nghiệm thu, mục đó cần nguồn cùng phiên bản trên một trong hai nền tảng hoặc bằng chứng cho phép phân phối.
