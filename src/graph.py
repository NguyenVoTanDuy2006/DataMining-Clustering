"""Lan truyền đặc trưng trên đồ thị có thuộc tính (bước đầu tiên của SAGSC).

Cài đặt quy ước self-loop và chuẩn hóa theo Eq. (1) của paper, sau đó áp dụng
toán tử đã chuẩn hóa ``p`` lần lên đặc trưng của các node.
"""

from numbers import Integral

import numpy as np
from scipy import sparse

# Hai kiểu chuẩn hóa: symmetric dùng cho Full SAGSC, random_walk dùng cho ablation AB3.
NORMALIZATIONS = ("symmetric", "random_walk")


def propagate_features(adjacency, features, *, p: int, normalization: str = "symmetric"):
    """Làm trơn đặc trưng node trên đồ thị đã thêm self-loop.

    Tham số:
        adjacency: Ma trận kề ``n x n`` (ndarray hoặc ma trận/mảng thưa SciPy)
            của đồ thị vô hướng: số thực, hữu hạn, không âm và đối xứng tuyệt đối.
        features: ndarray ``n x d`` số thực, hữu hạn; hàng ``i`` ứng với node ``i``.
        p: Số lượt lan truyền, là số nguyên không âm.
        normalization: ``"symmetric"`` cho ``D^-1/2 (A + I) D^-1/2`` hoặc
            ``"random_walk"`` cho ``D^-1 (A + I)``.

    Trả về:
        ``H``, một ndarray float64 mới có shape ``n x d``, giữ nguyên thứ tự node.

    Lỗi:
        ValueError: Đầu vào hoặc tham số không hợp lệ.
        RuntimeError: Phép tính không cho ra kết quả hữu hạn.
    """
    # Kiểm tra mọi tham số trước, kể cả khi p = 0. bool bị loại vì là lớp con của int.
    if isinstance(p, bool) or not isinstance(p, Integral) or p < 0:
        raise ValueError(f"p must be a non-negative integer, got {p!r}")
    if not isinstance(normalization, str) or normalization not in NORMALIZATIONS:
        raise ValueError(
            f"normalization must be one of {NORMALIZATIONS}, got {normalization!r}"
        )
    matrix = _validated_adjacency(adjacency)
    propagated = _validated_features(features, matrix.shape[0])
    if p == 0:
        return propagated

    operator = _normalized_operator(matrix, normalization)
    # Nhân lặp S @ H thay vì tính S^p, để toán tử không bị đặc dần.
    for _ in range(p):
        propagated = operator @ propagated
        if not np.isfinite(propagated).all():
            raise RuntimeError("propagation produced non-finite values")
    return propagated


def _validated_adjacency(adjacency):
    """Kiểm tra ma trận kề và trả về bản sao CSR kiểu float64."""
    if not (isinstance(adjacency, np.ndarray) or sparse.issparse(adjacency)):
        raise ValueError("adjacency must be an ndarray or a SciPy sparse matrix")
    shape = adjacency.shape
    if len(shape) != 2 or shape[0] != shape[1] or shape[0] == 0:
        raise ValueError(f"adjacency must be a non-empty square matrix, got {shape}")
    if adjacency.dtype.kind not in "biuf":
        raise ValueError(f"adjacency must be real-valued, got dtype {adjacency.dtype}")

    # Làm việc trên bản sao để không sửa dữ liệu của người gọi.
    matrix = sparse.csr_array(adjacency, dtype=np.float64, copy=True)
    # Cộng gộp các phần tử trùng vị trí trước khi kiểm tra giá trị.
    matrix.sum_duplicates()
    if not np.isfinite(matrix.data).all():
        raise ValueError("adjacency must contain only finite values")
    if (matrix.data < 0).any():
        raise ValueError("adjacency must not contain negative weights")
    if (matrix != matrix.T).nnz:
        raise ValueError("adjacency must be symmetric (undirected graph)")
    return matrix


def _validated_features(features, n_nodes):
    """Kiểm tra ma trận đặc trưng và trả về bản sao kiểu float64."""
    if not isinstance(features, np.ndarray):
        raise ValueError("features must be a dense ndarray")
    if features.ndim != 2 or features.shape[0] != n_nodes or features.shape[1] == 0:
        raise ValueError(
            f"features must have shape ({n_nodes}, d) with d > 0, got {features.shape}"
        )
    if features.dtype.kind not in "biuf":
        raise ValueError(f"features must be real-valued, got dtype {features.dtype}")

    copy = np.array(features, dtype=np.float64, copy=True)
    if not np.isfinite(copy).all():
        raise ValueError("features must contain only finite values")
    return copy


def _normalized_operator(matrix, normalization):
    """Dựng toán tử thưa đã chuẩn hóa từ ``A + I``."""
    # Thêm self-loop: phần tử đường chéo đã có sẵn cũng được cộng thêm 1.
    with_loops = (matrix + sparse.eye_array(matrix.shape[0], format="csr")).tocsr()
    # Bậc của node là tổng hàng sau khi thêm self-loop. Tràn số được bắt ngay bên dưới.
    with np.errstate(over="ignore"):
        degree = np.asarray(with_loops.sum(axis=1), dtype=np.float64).ravel()
    if not (np.isfinite(degree).all() and (degree > 0).all()):
        raise RuntimeError("node degree must be finite and positive")

    # random_walk: D^-1 (A + I)
    if normalization == "random_walk":
        return (sparse.diags_array(1.0 / degree) @ with_loops).tocsr()
    # symmetric: D^-1/2 (A + I) D^-1/2
    scaling = sparse.diags_array(1.0 / np.sqrt(degree))
    return (scaling @ with_loops @ scaling).tocsr()
