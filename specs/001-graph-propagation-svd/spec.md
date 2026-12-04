# Feature Specification: Graph Propagation và Truncated SVD

**Created** 2026-12-04  
**Status** Draft  
**Input** Hai bước đầu SAGSC do Khang phụ trách, theo task `06-01`, `06-02` và `07-01` trong [Master Checklist v2](../../docs/clustering_master_checklist_02-12_to_11-12_v2.md).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Lan truyền đặc trưng trên đồ thị (Priority: P1)

Thành viên tích hợp cần nhận đặc trưng đã trộn theo lân cận để dùng làm đầu vào
cho bước phân rã. Chế độ symmetric phục vụ Full SAGSC, còn random-walk phục vụ AB3.

**Independent Test** Dùng đồ thị đường thẳng 3 node và một cột đặc trưng.

**Acceptance Scenarios**

1. Với cạnh `1–2–3`, đặc trưng `[2, 0, 4]` và một lượt, symmetric trả đặc trưng
   `[1, 6/√6, 2]` theo thứ tự node.
2. Với cùng đầu vào, random-walk trả `[1, 2, 2]`. Hai chế độ dùng cùng self-loop.
3. Với hai lượt, đầu ra khớp phép áp dụng liên tiếp hai lượt cùng chế độ.

### User Story 2 - Lấy biểu diễn hạng thấp (Priority: P2)

Thành viên tích hợp cần các hướng chính từ đặc trưng đã lan truyền để chuyển
sang bước tạo affinity.

**Independent Test** Dùng ma trận đường chéo có singular values 3 và 1, giữ một hướng.

**Acceptance Scenarios**

1. Với ma trận đối chứng trên, phép chiếu giữ thành phần ứng với 3 và cho sai số
   Frobenius bằng 1. Đổi dấu singular vector vẫn cho cùng phép chiếu.
2. Với ma trận hợp lệ có `n` hàng và hạng ít nhất `k`, đầu ra có `n × k` phần tử
   theo shape và các cột trực chuẩn trong sai số số học.

### User Story 3 - Nhận lỗi đầu vào rõ ràng (Priority: P3)

Thành viên gọi module cần biết đầu vào nào gây lỗi để sửa dữ liệu hoặc cấu hình.

**Independent Test** Thử adjacency sai shape, giá trị NaN/Inf và số hướng vượt
hạng dữ liệu trong các lần kiểm tra độc lập.

**Acceptance Scenarios**

1. Đầu vào sai shape hoặc chứa NaN/Inf trả lỗi chỉ rõ điều kiện vi phạm.
2. Yêu cầu số hướng ngoài hạng khả dụng trả lỗi có thể chẩn đoán.

### Edge Cases

- Node cô lập giữ được đặc trưng của chính nó sau khi thêm self-loop.
- Với `p = 0`, đầu ra lan truyền bằng đặc trưng đầu vào.
- Với các singular values bằng nhau tại ranh giới chọn, nhiều không gian con có thể
  tối ưu như nhau. Kiểm tra sai số tái tạo và trực chuẩn thay vì cố định từng vector.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001** Cộng self-loop theo công thức paper và duy trì thứ tự node.
- **FR-002** Hỗ trợ symmetric normalization mặc định và random-walk trên cùng đồ
  thị có self-loop, bảo toàn shape đặc trưng sau `p` lượt.
- **FR-003** Trả `k` left singular vectors chính của đặc trưng đã lan truyền
  dưới dạng `n × k`, với khả năng tái lập khi dùng cùng cấu hình và seed.
- **FR-004** Giữ ma trận hệ số ở dạng nhân tử trong luồng chính.
- **FR-005** Báo rõ adjacency sai shape, số lượt hoặc số hướng không hợp lệ,
  rank thiếu và giá trị không hữu hạn.

### Key Entities

- **A và X** Adjacency vuông của đồ thị vô hướng và ma trận đặc trưng có cùng
  thứ tự node.
- **H** Ma trận đặc trưng sau lan truyền, cùng shape với X.
- **U** Ma trận nhân tử gồm `k` cột trực chuẩn. Mỗi hàng tương ứng một node.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001** Cả hai chế độ khớp đáp án tính tay trên toàn bộ 3 node và đáp án
  hai lượt khớp hai lần áp dụng liên tiếp trong sai số số học.
- **SC-002** Trên ví dụ hạng một, sai số tái tạo khớp đối chứng đầy đủ và sai số
  trực chuẩn nằm trong dung sai được ghi ở plan.
- **SC-003** Với từng dữ liệu lỗi trong User Story 3, thành viên nhận được lỗi
  xác định điều kiện vi phạm và không nhận kết quả chứa NaN/Inf.

## Assumptions

- Cho phép `p = 0` làm trường hợp không lan truyền. Báo lỗi khi `k` vượt hạng
  khả dụng. Ngưỡng xác định hạng số, solver và dung sai sẽ được ghi ở plan.
- Kernel, spectral embedding, K-Means, tích hợp `model.py` và benchmark thuộc
  các task tiếp theo.
- Công thức gốc nằm ở Eq. (1), (4), (5) và Algorithm 1 trong
  [paper.pdf](../../paper/paper.pdf).
