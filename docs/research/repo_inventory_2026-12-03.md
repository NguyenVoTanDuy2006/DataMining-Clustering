# Kiểm kê repository — 03/12/2026

- Task `00-02`
- Nhánh `02-12-Duy`
- Commit `5462998966e164725ce59d51817e6dad470af98adac0662f05b84f5936e62f4b` (`Add Marimo experiment notebook scaffolds`)
- Reviewer kiểm kê là Duy.
- Phạm vi kiểm kê gồm cấu trúc và bằng chứng hiện có trong repository.

## Quy ước trạng thái

- **Done:** tiêu chí có đầu ra và bằng chứng kiểm tra được.
- **Partial:** đã có một phần đầu ra nhưng còn thiếu hoặc chưa xác minh.
- **Blocked:** chưa thể nghiệm thu do một điều kiện phụ thuộc cụ thể chưa đạt.
- **Not started:** chưa có đầu ra/bằng chứng trong repo.

## Kết quả kiểm kê

| Hạng mục | Trạng thái | Bằng chứng và nhận xét |
|---|---|---|
| Cấu trúc repository | **Done** | Có `README.md`, `docs/`, `notebooks/`, `paper/`, `src/`, `tests/`, `configs/`, `results/`, `report/`; paper gốc nằm ở `paper/paper.pdf`. Remote có nhánh `master` tại commit nêu trên. Không có remote branch `main`. |
| Source | **Partial** | Có package `src/teamproject_clustering/` với `__init__.py` khung CLI; chưa có các module thuật toán, dữ liệu, metrics, tracking hay runner. |
| Tests | **Not started** | `tests/` chỉ có `.gitkeep`, chưa có test `test_*.py`. |
| Notebooks | **Partial** | Đủ sáu file Marimo; mỗi file có Markdown mô tả và import `teamproject_clustering`. Nội dung còn là scaffold, chưa có chạy thực nghiệm; Run All chưa được xác minh. |
| Dữ liệu | **Not started** | Chưa có dataset trong repo hoặc manifest dữ liệu ở `docs/research/`; README chưa liệt kê link tải dataset cụ thể. |
| Runs/kết quả | **Not started** | `results/raw/`, `results/tables/`, `results/figures/` chỉ có placeholder; README ghi W&B project chưa tạo và các run chưa chạy. |
| Báo cáo | **Partial** | `report/main.tex` điều phối các file trong `report/sections/`; hình sẽ lưu trong `report/figures/`. Template ở `report/template/`, file build ở `report/.output/`. Nội dung và `Report.pdf` cuối chưa có. |
| Link công khai | **Not started** | Theo xác nhận của Duy, repository hiện chưa public. Chưa có link GitHub public, Molab chưa publish notebook và W&B project chưa tạo. |

## Kết luận cho task `00-02`

Đã hoàn thành kiểm kê trên nhánh `02-12-Duy`. Checklist đã tick `00-02` sau khi Duy xác nhận `00-01` hoàn thành.
