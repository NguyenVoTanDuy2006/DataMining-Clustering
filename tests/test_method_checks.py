"""Kiểm chứng trên ma trận nhỏ các công thức được khẳng định trong method_spec.md.

Các hàm ở đây chỉ là đối chứng toán học cho đặc tả, không phải cài đặt của
``kernel.py`` hay ``spectral.py``.
"""

from itertools import combinations
from math import comb

import numpy as np
import pytest

from subspace import fit_subspace

N, K = 40, 3
BIASES = [0.0, 1.0 / np.sqrt(2.0)]


def factor():
    """U trực chuẩn lấy từ đặc trưng ngẫu nhiên cố định."""
    return fit_subspace(np.random.default_rng(0).standard_normal((N, 6)), k=K)


def kernel_matrix(left, bias):
    """M tính trực tiếp theo m_ij = (u_i . u_j + b)^2."""
    return (left @ left.T + bias) ** 2


def feature_map(u, bias, *, as_printed=False):
    """Feature map bậc hai; ``as_printed`` bỏ các hệ số như Eq. (8) trong PDF."""
    cross_scale = 1.0 if as_printed else np.sqrt(2.0)
    linear_scale = 1.0 if as_printed else np.sqrt(2.0 * bias)
    columns = [u[:, i] ** 2 for i in range(u.shape[1])]
    columns += [
        cross_scale * u[:, i] * u[:, j] for i, j in combinations(range(u.shape[1]), 2)
    ]
    columns += [linear_scale * u[:, i] for i in range(u.shape[1])]
    columns.append(np.full(len(u), bias))
    return np.column_stack(columns)


@pytest.mark.parametrize("bias", BIASES)
def test_feature_map_reproduces_kernel(bias):
    u = factor()
    q = feature_map(u, bias)
    assert q.shape == (N, comb(K + 2, 2))
    np.testing.assert_allclose(q @ q.T, kernel_matrix(u, bias), atol=1e-12)


def test_equation_8_as_printed_does_not_reproduce_kernel():
    u = factor()
    bias = 1.0 / np.sqrt(2.0)
    q = feature_map(u, bias, as_printed=True)
    assert np.abs(q @ q.T - kernel_matrix(u, bias)).max() > 1e-3


@pytest.mark.parametrize("bias", BIASES)
def test_affinity_is_nonnegative_psd_while_coefficients_have_negatives(bias):
    u = factor()
    affinity = kernel_matrix(u, bias)
    assert (u @ u.T).min() < 0
    assert affinity.min() >= 0
    assert np.linalg.eigvalsh(affinity).min() > -1e-12


@pytest.mark.parametrize("bias", BIASES)
def test_implicit_degree_equals_row_sums(bias):
    u = factor()
    q = feature_map(u, bias)
    np.testing.assert_allclose(
        q @ (q.T @ np.ones(N)), kernel_matrix(u, bias).sum(axis=1), atol=1e-12
    )


def test_degree_without_bias_equals_squared_row_norm():
    u = factor()
    np.testing.assert_allclose(
        kernel_matrix(u, 0.0).sum(axis=1), (u**2).sum(axis=1), atol=1e-12
    )


def test_degree_with_bias_is_bounded_away_from_zero():
    bias = 1.0 / np.sqrt(2.0)
    u = np.vstack([factor(), np.zeros(K)])
    assert kernel_matrix(u, bias).sum(axis=1).min() >= bias**2


def test_zero_row_gives_zero_degree_without_bias():
    u = np.vstack([factor(), np.zeros(K)])
    assert kernel_matrix(u, 0.0).sum(axis=1)[-1] == 0.0


@pytest.mark.parametrize("bias", BIASES)
def test_left_normalization_of_q(bias):
    u = factor()
    q = feature_map(u, bias)
    affinity = kernel_matrix(u, bias)
    degree = affinity.sum(axis=1)
    # D là n x n còn Q là n x m, nên Q D^-1/2 không nhân được.
    with pytest.raises(ValueError):
        q @ np.diag(degree**-0.5)
    normalized = q / np.sqrt(degree)[:, None]
    np.testing.assert_allclose(
        normalized @ normalized.T,
        affinity / np.sqrt(np.outer(degree, degree)),
        atol=1e-12,
    )
    left, values, _ = np.linalg.svd(normalized, full_matrices=False)
    assert values[0] == pytest.approx(1.0, abs=1e-12)
    leading = np.sqrt(degree) / np.linalg.norm(np.sqrt(degree))
    assert abs(left[:, 0] @ leading) == pytest.approx(1.0, abs=1e-10)


@pytest.mark.parametrize("bias", BIASES)
def test_affinity_does_not_depend_on_basis_of_u(bias):
    u = factor()
    rotation, _ = np.linalg.qr(np.random.default_rng(5).standard_normal((K, K)))
    np.testing.assert_allclose(
        kernel_matrix(u @ rotation, bias), kernel_matrix(u, bias), atol=1e-12
    )
