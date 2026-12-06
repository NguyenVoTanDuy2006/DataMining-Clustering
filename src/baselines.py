"""Các phương pháp baseline dùng để đối chiếu với SAGSC (DL-13).

Phân công theo kế hoạch nhóm và ``docs/research/method_spec.md``:
- Trung phụ trách :func:`kmeans_features` (K-Means trên ``X``) và
  :func:`sgc_kmeans` (SGC lan truyền ``H = S^p X`` rồi K-Means).
- Duy phụ trách :func:`spectral_graph` (Spectral Clustering trên ``A``), giữ
  chữ ký chuẩn tại đây để tích hợp tuần tự sau khi merge.
"""

from __future__ import annotations

from numbers import Integral

import numpy as np
from sklearn.cluster import KMeans

from graph import propagate_features

DEFAULT_N_INIT = 20
DEFAULT_MAX_ITER = 300
DEFAULT_TOL = 1e-4
DEFAULT_INIT = "k-means++"
DEFAULT_ALGORITHM = "lloyd"


def _validate_positive_int(value, name: str, *, minimum: int = 1, maximum: int | None = None) -> int:
    if isinstance(value, bool) or not isinstance(value, Integral):
        raise ValueError(f"{name} must be an integer, got {value!r}")
    iv = int(value)
    if iv < minimum or (maximum is not None and iv > maximum):
        bound = f"[{minimum}, {maximum}]" if maximum is not None else f">= {minimum}"
        raise ValueError(f"{name} must be in {bound}, got {value!r}")
    return iv


def _validated_features(features) -> np.ndarray:
    if not isinstance(features, np.ndarray):
        raise ValueError("features must be a dense ndarray")
    if features.ndim != 2 or 0 in features.shape:
        raise ValueError(f"features must be a non-empty 2-D array, got {features.shape}")
    if features.dtype.kind not in "biuf":
        raise ValueError(f"features must be real-valued, got dtype {features.dtype}")
    arr = np.asarray(features, dtype=np.float64)
    if not np.isfinite(arr).all():
        raise ValueError("features must contain only finite values")
    return arr


def kmeans_features(
    features: np.ndarray,
    *,
    k: int,
    seed: int = 0,
    n_init: int = DEFAULT_N_INIT,
) -> np.ndarray:
    """Chạy K-Means trên ma trận đặc trưng ``X`` theo cấu hình chuẩn DL-13.

    Tham số:
        features: Ma trận đặc trưng dense ``n x d``, số thực, hữu hạn.
        k: Số cụm, ``1 <= k <= n``.
        seed: Seed nguyên không âm truyền vào ``random_state``.
        n_init: Số lần khởi tạo ``k-means++`` (mặc định 20 theo DL-13).

    Trả về:
        Mảng nhãn cụm 1-D ``int64`` dài ``n``.
    """
    arr = _validated_features(features)
    k_int = _validate_positive_int(k, "k", minimum=1, maximum=arr.shape[0])
    seed_int = _validate_positive_int(seed, "seed", minimum=0)
    n_init_int = _validate_positive_int(n_init, "n_init", minimum=1)

    model = KMeans(
        n_clusters=k_int,
        n_init=n_init_int,
        init=DEFAULT_INIT,
        max_iter=DEFAULT_MAX_ITER,
        tol=DEFAULT_TOL,
        algorithm=DEFAULT_ALGORITHM,
        random_state=seed_int,
    )
    labels = model.fit_predict(arr)
    return np.asarray(labels, dtype=np.int64)


def sgc_kmeans(
    adjacency,
    features: np.ndarray,
    *,
    p: int,
    k: int,
    seed: int = 0,
    n_init: int = DEFAULT_N_INIT,
    normalization: str = "symmetric",
) -> np.ndarray:
    """Baseline SGC + K-Means: lan truyền ``H = S^p X`` rồi chạy :func:`kmeans_features`.

    Tái dùng trực tiếp :func:`graph.propagate_features` để đảm bảo cùng toán tử
    lan truyền và quy ước self-loop với SAGSC.
    """
    propagated = propagate_features(
        adjacency, features, p=p, normalization=normalization
    )
    return kmeans_features(propagated, k=k, seed=seed, n_init=n_init)


def spectral_graph(
    adjacency,
    *,
    k: int,
    seed: int = 0,
) -> np.ndarray:
    """Baseline Spectral Clustering trên đồ thị ``A`` (do Duy cài đặt ở task 06-08)."""
    raise NotImplementedError(
        "spectral_graph is owned by Duy (task 06-08) and not yet integrated on this branch."
    )
