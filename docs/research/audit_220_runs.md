# Biên bản Audit Thực nghiệm Final — 220/220 Run (`09-12`)

Ngày audit: 2026-12-08 · Phụ trách: Trung (TV2)  
Lệnh kiểm toán: `uv run python src/tracking.py --audit --source csv`  
Nguồn dữ liệu: [results/tables/runs_summary.csv](../../results/tables/runs_summary.csv) · Kết quả JSON: [results/tables/audit_220_summary.json](../../results/tables/audit_220_summary.json)

---

## 1. Kết quả kiểm toán tổng thể (`passed: true`)

| Tiêu chí kiểm toán | Kết quả | Yêu cầu | Trạng thái |
| --- | ---: | ---: | --- |
| Tổ hợp final dự kiến (E1 120 + E3 mới 60 + E4 40) | **220 / 220** | 220 | PASS |
| Tổng số dòng trong `runs_summary.csv` | **230** *(gồm thêm 10 run đối chứng `E3 acm full`)* | 220 hoặc 240 | PASS |
| Tổ hợp bị thiếu (`missing_count`) | **0** | 0 | PASS |
| Tổ hợp bị trùng (`duplicate_count`) | **0** | 0 | PASS |
| Run thất bại (`failed_count`) | **0** | 0 | PASS |
| Run thiếu `wandb_id` (`missing_wandb_count`) | **0** *(230/230 `wandb_id` duy nhất)* | 0 | PASS |
| Sai lệch SHA-256 dataset (`checksum_mismatch_count`) | **0** | 0 | PASS |
| Run E2 giả lập (`e2_synthetic_runs`) | **0** *(E2 tái sử dụng 100% từ 120 run E1)* | 0 | PASS |
| Trộn stage (`pilot`/`smoke`/`author`) vào `final` | **0** *(100% dòng là `stage == "final"`)* | 0 | PASS |

---

## 2. Phân bổ theo thực nghiệm & W&B Project

Project W&B công khai duy nhất của nhóm:
- **URL**: https://forge.coreweave.com/wandb/lekhangphuc24127180-hcmus/sagsc-clustering-reproduction
- **Entity / Project**: `lekhangphuc24127180-hcmus` / `sagsc-clustering-reproduction`

| Thực nghiệm | Số run trong CSV | Chi tiết tổ hợp (đủ seed 0–9, không chọn seed đẹp) | W&B group / filter |
| --- | ---: | --- | --- |
| **E1** | **120** | ACM (40), DBLP (40), Wiki (40) × 4 method (`kmeans`, `sc`, `sgc_kmeans`, `sagsc`) × 10 seed | `experiment=E1` (`E1_acm`, `E1_dblp`, `E1_wiki`) |
| **E2** | **0 mới** | Tái sử dụng toàn bộ 120 run `final` của E1 qua `results/tables/e2_runtime_summary.csv` | Tham chiếu `experiment=E1` |
| **E3** | **70** | ACM (`ab1_no_bias`, `ab2_no_affinity_norm`, `ab3_random_walk`, `full` = 40) + Wiki (`ab1_no_bias`, `ab2_no_affinity_norm`, `ab3_random_walk` = 30; ghép đối chứng `E1 wiki sagsc full`) | `experiment=E3` (`E3_acm`, `E3_wiki`) |
| **E4** | **40** | Cora × 4 method (`kmeans`, `sc`, `sgc_kmeans`, `sagsc`) × 10 seed (`p=2, k=7`) | `experiment=E4` (`E4_cora`) |
| **Author code (`09-11`)** | **30** *(tách riêng)* | Chạy ở môi trường TensorFlow CPU 2.15.1 riêng biệt tại commit `97a6e01` (ACM, DBLP, Wiki × 10 seed), không trộn vào `runs_summary.csv` | Stage riêng (`01_main_quality.ipynb`) |

---

## 3. Ghi nhận truy vết Commit (Provenance)

| Commit prefix | Số run | Phạm vi |
| --- | ---: | --- |
| `9baadcb` | 180 | Toàn bộ 120 run E1 (ACM, DBLP, Wiki) + 60 run E3 (ACM/Wiki) chạy trên commit khóa benchmark (`08-07`) |
| `da524e0` | 10 | 10 run đối chứng `E3 acm sagsc full` |
| `c3fb868` | 20 | `E4 cora kmeans` (10) + `E4 cora sgc_kmeans` (10) |
| `d725c9e` | 10 | `E4 cora sagsc` (10) |
| `bd61d6e` | 10 | `E4 cora sc` (10) |

Tất cả các commit trên giữ nguyên hoàn toàn công thức thuật toán, cấu hình `configs/experiments.json` và SHA-256 trong `configs/datasets_manifest.json`.
