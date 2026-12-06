"""Các độ đo đánh giá phân cụm chuẩn theo DL-14 (ACC, NMI, ARI).

Quy ước lưu trữ và báo cáo:
- :func:`evaluate` trả về từ điển ``{"acc", "nmi", "ari"}`` dạng ``float`` trên
  thang 0–1 (ARI có thể âm trong ``[-1, 1]``).
- ACC (Clustering Accuracy / CA) ghép nhãn tối ưu bằng thuật toán Hungarian
  (``scipy.optimize.linear_sum_assignment``), hỗ trợ cả trường hợp số cụm dự
  đoán ít hơn hoặc nhiều hơn số lớp thật.
- NMI dùng ``sklearn.metrics.normalized_mutual_info_score`` với
  ``average_method="arithmetic"``.
- Khi xuất bảng báo cáo theo định dạng Table 3 của paper, nhân 100 thành %.
"""

from __future__ import annotations

from typing import Mapping

import numpy as np
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score


def _validated_labels(y_true, y_pred) -> tuple[np.ndarray, np.ndarray]:
    """Kiểm tra hai mảng nhãn 1-D cùng độ dài, khác rỗng và hữu hạn."""
    true_arr = np.asarray(y_true)
    pred_arr = np.asarray(y_pred)
    if true_arr.ndim != 1 or pred_arr.ndim != 1:
        raise ValueError(
            f"y_true and y_pred must be 1-D arrays, got shapes {true_arr.shape} and {pred_arr.shape}"
        )
    if true_arr.size == 0:
        raise ValueError("y_true and y_pred must be non-empty")
    if true_arr.shape != pred_arr.shape:
        raise ValueError(
            f"y_true and y_pred must have identical length, got {true_arr.shape[0]} and {pred_arr.shape[0]}"
        )
    if true_arr.dtype.kind == "f" and not np.isfinite(true_arr).all():
        raise ValueError("y_true must not contain NaN or Inf")
    if pred_arr.dtype.kind == "f" and not np.isfinite(pred_arr).all():
        raise ValueError("y_pred must not contain NaN or Inf")
    return true_arr, pred_arr


def clustering_accuracy(y_true, y_pred) -> float:
    """Tính Clustering Accuracy (ACC) bằng ghép nhãn tối ưu Hungarian."""
    true_arr, pred_arr = _validated_labels(y_true, y_pred)
    _, true_idx = np.unique(true_arr, return_inverse=True)
    _, pred_idx = np.unique(pred_arr, return_inverse=True)

    n_true = int(true_idx.max()) + 1
    n_pred = int(pred_idx.max()) + 1
    dim = max(n_true, n_pred)

    contingency = np.zeros((dim, dim), dtype=np.int64)
    np.add.at(contingency, (pred_idx, true_idx), 1)

    row_ind, col_ind = linear_sum_assignment(contingency.max() - contingency)
    matched = int(contingency[row_ind, col_ind].sum())
    return float(matched / true_arr.size)


def evaluate(y_true, y_pred) -> dict[str, float]:
    """Tính bộ ba độ đo ``{"acc", "nmi", "ari"}`` trên thang 0–1 (ARI ∈ [-1, 1])."""
    true_arr, pred_arr = _validated_labels(y_true, y_pred)
    acc = clustering_accuracy(true_arr, pred_arr)
    nmi = float(
        normalized_mutual_info_score(
            true_arr, pred_arr, average_method="arithmetic"
        )
    )
    ari = float(adjusted_rand_score(true_arr, pred_arr))
    return {"acc": acc, "nmi": nmi, "ari": ari}


def format_metrics_pct(
    metrics: Mapping[str, float], *, decimals: int = 1
) -> dict[str, str]:
    """Định dạng các độ đo từ thang 0–1 sang phần trăm để trình bày bảng."""
    return {key: f"{100.0 * float(val):.{decimals}f}" for key, val in metrics.items()}
