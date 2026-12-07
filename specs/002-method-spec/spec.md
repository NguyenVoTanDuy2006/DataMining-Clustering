# Feature Specification: Đặc tả phương pháp, interface và nhật ký quyết định

**Created** 2026-12-05
**Status** Draft
**Input** Task `05-01`, `05-03`, `05-04`, `05-05` của Khang trong [Master Checklist v2](../../docs/clustering_master_checklist_02-12_to_11-12_v2.md).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Hiểu phương pháp từ một tài liệu (Priority: P1)

Thành viên nhóm cần ký hiệu, shape, hàm mục tiêu, sơ đồ và pseudo-code thống nhất.

**Acceptance Scenarios**

1. Mỗi ma trận trong pipeline có shape; mỗi module nêu làm gì, tại sao và cách hoạt động.
2. Mỗi tính chất lý thuyết ghi rõ là paper nêu hay nhóm suy ra.

### User Story 2 - Code song song theo interface chung (Priority: P2)

Duy và Trung cần biết kiểu dữ liệu, shape, tham số, seed, đầu ra và lỗi của từng module.

**Acceptance Scenarios**

1. Có đủ loader, graph, subspace, kernel, spectral, model, baseline, metrics, tracking.
2. Mỗi interface ghi người phụ trách và trạng thái xác nhận.

### User Story 3 - Tra cứu quyết định và cấu hình (Priority: P3)

Người chạy thí nghiệm cần bốn cấu hình ablation và lý do của từng quyết định.

**Acceptance Scenarios**

1. Mỗi biến thể khác Full đúng một thành phần.
2. Mỗi chỗ paper không nhất quán hoặc không nêu có quyết định, lý do và cách đối chiếu.

### Edge Cases

- Thiếu hạng số, degree affinity bằng 0, singular value bằng nhau.

## Requirements *(mandatory)*

- **FR-001** Ghi ký hiệu, shape, hàm mục tiêu, pipeline, sơ đồ tự vẽ và pseudo-code.
- **FR-002** Ghi tính chất lý thuyết kèm nguồn; không tự tạo định lý của paper.
- **FR-003** Mô tả interface của chín module kể trên.
- **FR-004** Chốt bốn cấu hình, tham số và xử lý thiếu hạng.
- **FR-005** Ghi nhật ký quyết định có nguồn, lý do, đối chứng và trạng thái.
- **FR-006** Không ghi xác nhận của người chưa xác nhận.

## Success Criteria *(mandatory)*

- **SC-001** Mọi công thức nhóm khẳng định khác hoặc bổ sung paper về kernel và chuẩn hóa có kiểm chứng trên ma trận nhỏ.
- **SC-002** Đủ chín module và bốn cấu hình.
- **SC-003** Mỗi mục thuộc Duy hoặc Trung có trạng thái chờ cho đến khi được xác nhận.

## Assumptions

- Test kiểm chứng ở đây hỗ trợ `05-02` nhưng không thay cho kiểm chứng của Duy.
- Cài đặt kernel, spectral, model, dữ liệu và metrics thuộc task khác.
