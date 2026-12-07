# Tasks: Đặc tả phương pháp

**Đầu vào** [Spec](spec.md), [plan](plan.md). Đầu ra [method_spec.md](../../docs/research/method_spec.md).

- [X] T001 [US1] Viết kiểm chứng công thức trong `tests/test_method_checks.py`.
- [X] T002 [US1] Viết ký hiệu, objective, pipeline, pseudo-code, module và tính chất (mục 1–5 của `docs/research/method_spec.md`).
- [X] T003 [US2] Viết interface chín module (mục 6).
- [X] T004 [US3] Viết bốn cấu hình, tham số và xử lý lỗi (mục 7).
- [X] T005 [US3] Viết nhật ký quyết định (mục 8).
- [ ] T006 Khang đọc và xác nhận bản đề xuất (mục 9).
- [ ] T007 Duy xác nhận phần kernel, spectral và `05-02`.
- [ ] T008 Trung xác nhận phần data, baselines, metrics, tracking.

## Bằng chứng

Ngày 2026-12-05, `uv run pytest`: 137 passed, gồm 14 kiểm chứng công thức.

Ngày 2026-12-05, Khang xác nhận interface `model`, cách xử lý thiếu hạng và zero degree,
$p$ và seed. T006 còn mở cho mục 1–5 và DL-01 đến DL-05.
