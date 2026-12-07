# Implementation Plan: Đặc tả phương pháp

**Feature** `002-method-spec` · **Spec** [spec.md](spec.md)

## Summary

Soạn [method_spec.md](../../docs/research/method_spec.md) từ paper, spec 001 và
[kế hoạch](../../docs/clustering_plan.md).

## Technical Context

| Mục | Thiết kế |
| --- | --- |
| Đầu ra | Một file Markdown, sơ đồ Mermaid tự vẽ |
| Kiểm chứng | `tests/test_method_checks.py` trên ma trận nhỏ |
| Phạm vi | Đặc tả; không cài module mới |

## Constitution Check

| Nguyên tắc | Cách đáp ứng |
| --- | --- |
| Cài đặt độc lập | Công thức dẫn từ PDF; không dùng code tác giả |
| Kiểm chứng toán | Đối chiếu kernel, degree, chuẩn hóa bằng tính trực tiếp |
| Khả năng mở rộng | Không dựng $C$, $M$ trong pipeline |
| Tái lập | Chốt seed, solver, tolerance, cấu hình |
| Bằng chứng | Giữ trạng thái chờ cho đến khi có người xác nhận |
