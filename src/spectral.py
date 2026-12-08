"""Spectral embedding of SAGSC's implicit affinity."""

from numbers import Integral

import numpy as np

from kernel import _as_finite_matrix, affinity_degree


def spectral_embedding(q, *, k, normalize_affinity=True):
    """Return an n-by-k embedding from left singular vectors 2 through k+1.

    With normalization, scale the rows of Q by their inverse square root
    degree. AB2 uses Q directly. No additional row L2 scaling is applied.
    Raise ValueError for inadequate numerical rank or invalid inputs.
    """
    q = _as_finite_matrix(q, "q")
    if isinstance(k, bool) or not isinstance(k, Integral) or not 1 <= k < min(q.shape):
        raise ValueError("k must be a positive integer with k+1 <= min(q.shape)")
    if not isinstance(normalize_affinity, (bool, np.bool_)):
        raise ValueError("normalize_affinity must be boolean")

    if normalize_affinity:
        degree = affinity_degree(q)
        if np.any(degree <= (q.shape[0] * np.finfo(q.dtype).eps) * degree.max()):
            raise ValueError("affinity degree is nonpositive or numerically zero")
        q = q / np.sqrt(degree)[:, None]

    left, values, _ = np.linalg.svd(q, full_matrices=False)
    tolerance = max(q.shape) * np.finfo(q.dtype).eps * values[0]
    if values[k] <= tolerance:
        raise ValueError(f"numerical rank of spectral input is below k+1={k + 1}")
    return np.ascontiguousarray(left[:, 1:k + 1])
