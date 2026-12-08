"""Mô hình SAGSC: ghép graph, subspace, kernel, spectral và K-Means (Algorithm 1).

Đường đi dữ liệu (xem ``docs/research/method_spec.md``, mục 3 và 6)::

    (A, X) -> H = S^p X -> U (n x k) -> Q = Phi(U) (n x m) -> Z (n x k) -> nhãn

Không bước nào dựng ma trận ``n x n`` dense.
"""

from __future__ import annotations

from collections.abc import Mapping
from numbers import Integral

import numpy as np
from sklearn.cluster import KMeans

from baselines import (
    DEFAULT_ALGORITHM,
    DEFAULT_INIT,
    DEFAULT_MAX_ITER,
    DEFAULT_N_INIT,
    DEFAULT_TOL,
)
from graph import NORMALIZATIONS, propagate_features
from kernel import feature_map
from spectral import spectral_embedding
from subspace import fit_subspace

# Bias của quadratic kernel theo paper (tr. 7563).
DEFAULT_BIAS = 1.0 / np.sqrt(2.0)

REQUIRED_KEYS = ("k", "p")
OPTIONAL_DEFAULTS = {
    "bias": DEFAULT_BIAS,
    "graph_normalization": "symmetric",
    "normalize_affinity": True,
    "seed": 0,
    "n_init": DEFAULT_N_INIT,
}


def fit_predict(adjacency, features, config):
    """Phân cụm node bằng SAGSC và trả về nhãn cùng spectral embedding.

    Tham số:
        adjacency: Ma trận kề ``n x n`` đối xứng, không âm (ndarray hoặc scipy sparse).
        features: Ma trận đặc trưng dense ``n x d``.
        config: Ánh xạ cấu hình. Bắt buộc có ``k`` (số cụm) và ``p`` (số lượt
            lan truyền). Tùy chọn, kèm mặc định của cấu hình Full:

            - ``bias``: bias của kernel, ``1/sqrt(2)``; ``0`` cho NoBias (AB1).
            - ``graph_normalization``: ``"symmetric"``; ``"random_walk"`` cho AB3.
            - ``normalize_affinity``: ``True``; ``False`` cho NoAffinityNorm (AB2).
            - ``seed``: ``0``, dùng cho SVD và ``random_state`` của K-Means.
            - ``n_init``: số lần khởi tạo K-Means, ``20``.

    Trả về:
        Cặp ``(labels, embedding)``: ``labels`` là mảng ``int64`` dài ``n`` có
        giá trị trong ``[0, k)``; ``embedding`` là ``Z`` kiểu ``float64`` shape
        ``(n, k)``.

    Lỗi:
        ValueError: Cấu hình hoặc đầu vào không hợp lệ; ``k`` lớn hơn hạng số của
            ``H``; bậc affinity bằng 0 (chỉ có thể xảy ra khi ``bias = 0``); ``Q``
            không đủ ``k + 1`` hướng. Không tự giảm ``k`` hay thêm epsilon.
        RuntimeError: Bước SVD hoặc lan truyền không cho kết quả dùng được.
    """
    settings = _validated_config(config)
    k, seed = settings["k"], settings["seed"]

    # Bước 1: làm trơn đặc trưng trên đồ thị, H = S^p X.
    propagated = propagate_features(
        adjacency,
        features,
        p=settings["p"],
        normalization=settings["graph_normalization"],
    )
    # Bước 2: nhân tử U gồm k left singular vector dẫn đầu của H.
    factor = fit_subspace(propagated, k=k, seed=seed)
    # Bước 3 và 4: feature map Q = Phi(U) rồi embedding phổ ngầm Z.
    mapped = feature_map(factor, bias=settings["bias"])
    embedding = spectral_embedding(
        mapped, k=k, normalize_affinity=settings["normalize_affinity"]
    )
    # Bước 5: K-Means trên các hàng của Z.
    labels = KMeans(
        n_clusters=k,
        n_init=settings["n_init"],
        init=DEFAULT_INIT,
        max_iter=DEFAULT_MAX_ITER,
        tol=DEFAULT_TOL,
        algorithm=DEFAULT_ALGORITHM,
        random_state=seed,
    ).fit_predict(embedding)
    return np.asarray(labels, dtype=np.int64), embedding


def _validated_config(config):
    """Kiểm tra khóa của ``config`` và điền giá trị mặc định cho khóa tùy chọn."""
    if not isinstance(config, Mapping):
        raise ValueError(f"config must be a mapping, got {type(config).__name__}")
    allowed = set(REQUIRED_KEYS) | set(OPTIONAL_DEFAULTS)
    unknown = sorted(set(config) - allowed, key=str)
    if unknown:
        raise ValueError(f"config has unknown keys: {unknown}")
    missing = [key for key in REQUIRED_KEYS if key not in config]
    if missing:
        raise ValueError(f"config is missing required keys: {missing}")

    settings = {**OPTIONAL_DEFAULTS, **config}
    if (
        not isinstance(settings["graph_normalization"], str)
        or settings["graph_normalization"] not in NORMALIZATIONS
    ):
        raise ValueError(
            f"graph_normalization must be one of {NORMALIZATIONS}, "
            f"got {settings['graph_normalization']!r}"
        )
    if not isinstance(settings["normalize_affinity"], (bool, np.bool_)):
        raise ValueError("normalize_affinity must be a boolean")
    n_init = settings["n_init"]
    if isinstance(n_init, bool) or not isinstance(n_init, Integral) or n_init < 1:
        raise ValueError(f"n_init must be a positive integer, got {n_init!r}")
    # k, p, seed, bias do graph, subspace và kernel tự kiểm tra và báo ValueError.
    return settings
