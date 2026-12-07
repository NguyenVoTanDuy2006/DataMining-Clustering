"""Nhân tử không gian con hạng thấp của đặc trưng đã lan truyền (bước hai của SAGSC).

Algorithm 1 của paper chỉ cần ``k`` left singular vector dẫn đầu ``U``;
ma trận hệ số ``C = U U^T`` không bao giờ được dựng tường minh.
"""

from numbers import Integral

import numpy as np
from scipy.sparse.linalg import svds

# Các mặc định do nhóm chọn khi thiết kế (research.md), không phải tham số của paper.
DENSE_SVD_MAX_DIM = 64
ORTHONORMALITY_TOL = 1e-8


def fit_subspace(propagated_features, *, k: int, seed: int = 0):
    """Trả về ``k`` left singular vector dẫn đầu của đặc trưng đã lan truyền.

    Ma trận nhỏ, hoặc khi cần mọi hướng (``k = min(n, d)``), dùng economy SVD
    của NumPy. Các trường hợp còn lại dùng partial SVD PROPACK của SciPy.

    Tham số:
        propagated_features: Ma trận ``H`` là ndarray ``n x d`` khác rỗng, số thực,
            hữu hạn.
        k: Số hướng giữ lại, ``1 <= k <= min(n, d)`` và không vượt hạng số của ``H``.
        seed: Seed nguyên không âm cho solver partial.

    Trả về:
        ``U``, ndarray float64 shape ``(n, k)``, các cột trực chuẩn và sắp theo
        singular value giảm dần.

    Lỗi:
        ValueError: Đầu vào hoặc tham số không hợp lệ, gồm cả ``k`` lớn hơn hạng số.
        RuntimeError: Solver thất bại hoặc trả kết quả không dùng được.
    """
    matrix = _validated_matrix(propagated_features)
    smaller_dim = min(matrix.shape)
    if isinstance(k, bool) or not isinstance(k, Integral) or not 1 <= k <= smaller_dim:
        raise ValueError(f"k must be an integer in [1, {smaller_dim}], got {k!r}")
    if isinstance(seed, bool) or not isinstance(seed, Integral) or seed < 0:
        raise ValueError(f"seed must be a non-negative integer, got {seed!r}")
    if not matrix.any():
        raise ValueError(f"numerical rank is 0 (all-zero matrix), below k={k}")

    # Chọn solver: ma trận nhỏ hoặc cần đủ mọi hướng thì tính SVD thường.
    use_dense = max(matrix.shape) <= DENSE_SVD_MAX_DIM or k == smaller_dim
    try:
        if use_dense:
            factor, values, _ = np.linalg.svd(matrix, full_matrices=False)
        else:
            factor, values, _ = svds(
                matrix,
                k=int(k),
                solver="propack",
                which="LM",
                return_singular_vectors="u",
                rng=np.random.default_rng(seed),
            )
    except Exception as error:
        raise RuntimeError(f"SVD solver failed for k={k}: {error}") from error
    _require_finite(factor, values)

    # Solver không đảm bảo thứ tự, nên tự sắp theo singular value giảm dần.
    order = np.argsort(values)[::-1][:k]
    factor = np.array(factor[:, order], dtype=np.float64)
    values = values[order]

    # Ngưỡng hạng số: max(n, d) * eps * sigma lớn nhất.
    tolerance = max(matrix.shape) * np.finfo(np.float64).eps * values[0]
    if values[-1] <= tolerance:
        raise ValueError(f"numerical rank of propagated_features is below k={k}")
    if not use_dense:
        _check_partial_factor(matrix, factor, tolerance)
    return factor


def _validated_matrix(propagated_features):
    """Kiểm tra shape, kiểu và giá trị rồi trả đầu vào dưới dạng float64."""
    if not isinstance(propagated_features, np.ndarray):
        raise ValueError("propagated_features must be a dense ndarray")
    if propagated_features.ndim != 2 or 0 in propagated_features.shape:
        raise ValueError(
            "propagated_features must be a non-empty 2-D array, "
            f"got shape {propagated_features.shape}"
        )
    if propagated_features.dtype.kind not in "biuf":
        raise ValueError(
            "propagated_features must be real-valued, "
            f"got dtype {propagated_features.dtype}"
        )
    matrix = np.asarray(propagated_features, dtype=np.float64)
    if not np.isfinite(matrix).all():
        raise ValueError("propagated_features must contain only finite values")
    return matrix


def _require_finite(*arrays):
    """Báo lỗi nếu solver trả về NaN hoặc Inf."""
    if not all(np.isfinite(array).all() for array in arrays):
        raise RuntimeError("SVD solver returned non-finite values")


def _check_partial_factor(matrix, factor, tolerance):
    """Loại các kết quả partial SVD mà ngưỡng singular value không bắt được.

    Với đầu vào thiếu hạng, PROPACK có thể trả singular value giả kèm ``U`` không
    trực chuẩn. Vì ``rank(U^T H) <= rank(H)``, phép chiếu này làm lộ phần hạng thiếu.
    """
    # Bước 1: kiểm tra hạng qua U^T H.
    projected = np.linalg.svd(factor.T @ matrix, compute_uv=False)
    _require_finite(projected)
    if projected[-1] <= tolerance:
        raise ValueError(
            f"numerical rank of propagated_features is below k={factor.shape[1]}"
        )
    # Bước 2: kiểm tra các cột của U có trực chuẩn không.
    deviation = np.abs(factor.T @ factor - np.eye(factor.shape[1])).max()
    if deviation > ORTHONORMALITY_TOL:
        raise RuntimeError(
            f"SVD solver did not return orthonormal columns (deviation {deviation:.2e})"
        )
