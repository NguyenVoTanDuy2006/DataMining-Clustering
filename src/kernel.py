"""Explicit quadratic feature map and implicit affinity degree for SAGSC."""

from numbers import Real

import numpy as np


def _as_finite_matrix(values, name):
    matrix = np.asarray(values)
    if matrix.ndim != 2 or 0 in matrix.shape or matrix.dtype.kind not in "biuf":
        raise ValueError(f"{name} must be a non-empty real matrix")
    matrix = matrix.astype(np.float64, copy=False)
    if not np.isfinite(matrix).all():
        raise ValueError(f"{name} must be finite")
    return matrix


def feature_map(u, *, bias):
    """Map each row of U to quadratic features for (u_i @ u_j + bias)**2.

    Bias must be a finite nonnegative scalar. The output has (k+1)(k+2)/2
    columns for k input columns, including the zero columns at bias=0.
    """
    u = _as_finite_matrix(u, "u")
    if isinstance(bias, bool) or not isinstance(bias, Real) or not np.isfinite(bias) or bias < 0:
        raise ValueError("bias must be a finite nonnegative real scalar")

    i, j = np.triu_indices(u.shape[1], k=1)
    with np.errstate(over="ignore", invalid="ignore"):
        q = np.column_stack((
            u**2,
            np.sqrt(2.0) * (u[:, i] * u[:, j]),
            (np.sqrt(2.0) * np.sqrt(bias)) * u,
            np.full(u.shape[0], bias),
        ))
    if not np.isfinite(q).all():
        raise ValueError("quadratic feature map overflowed")
    return q


def affinity_degree(q):
    """Return row sums of QQᵀ as a vector without constructing the affinity."""
    q = _as_finite_matrix(q, "q")
    with np.errstate(over="ignore", invalid="ignore"):
        degree = q @ q.sum(axis=0)
    if not np.isfinite(degree).all():
        raise ValueError("affinity degree overflowed")
    return degree
