"""Test nhân tử truncated SVD của đặc trưng đã lan truyền."""

import numpy as np
import pytest
from scipy import sparse

import subspace
from graph import propagate_features
from subspace import fit_subspace

TOL = {"rtol": 1e-8, "atol": 1e-10}


def matrix_with_spectrum(n, d, singular_values, seed=1):
    """Ma trận ngẫu nhiên n x d có các singular value khác 0 đúng như cho trước."""
    rng = np.random.default_rng(seed)
    left, _ = np.linalg.qr(rng.standard_normal((n, len(singular_values))))
    right, _ = np.linalg.qr(rng.standard_normal((d, len(singular_values))))
    return (left * singular_values) @ right.T


def reconstruction_error(matrix, factor):
    return np.linalg.norm(matrix - factor @ (factor.T @ matrix))


def reference_error(matrix, k):
    values = np.linalg.svd(matrix, compute_uv=False)
    return np.linalg.norm(values[k:])


def assert_orthonormal(factor):
    np.testing.assert_allclose(factor.T @ factor, np.eye(factor.shape[1]), **TOL)


@pytest.mark.parametrize("k, error", [(1, 1.0), (2, 0.0)])
def test_diagonal_reference(k, error):
    matrix = np.diag([3.0, 1.0])
    factor = fit_subspace(matrix, k=k)
    assert factor.shape == (2, k)
    assert factor.dtype == np.float64
    assert_orthonormal(factor)
    np.testing.assert_allclose(reconstruction_error(matrix, factor), error, **TOL)


@pytest.mark.parametrize("shape", [(10, 4), (4, 10), (100, 5), (5, 100)])
def test_k_equal_to_smaller_dimension(shape):
    matrix = np.random.default_rng(3).standard_normal(shape)
    k = min(shape)
    factor = fit_subspace(matrix, k=k)
    assert factor.shape == (shape[0], k)
    assert_orthonormal(factor)
    np.testing.assert_allclose(reconstruction_error(matrix, factor), 0.0, atol=1e-10)


def test_tied_singular_values_at_boundary():
    matrix = np.diag([5.0, 3.0, 3.0, 1.0])
    factor = fit_subspace(matrix, k=2)
    assert_orthonormal(factor)
    np.testing.assert_allclose(np.linalg.norm(factor.T @ matrix) ** 2, 34.0, **TOL)


@pytest.mark.parametrize("shape", [(100, 80), (200, 20), (20, 200), (65, 65)])
def test_partial_branch_matches_economy_svd(shape):
    matrix = matrix_with_spectrum(*shape, [10.0, 8.0, 6.0, 4.0, 2.0, 1.0])
    factor = fit_subspace(matrix, k=3, seed=7)
    assert factor.shape == (shape[0], 3)
    assert factor.dtype == np.float64
    assert_orthonormal(factor)
    np.testing.assert_allclose(
        reconstruction_error(matrix, factor),
        reference_error(matrix, 3),
        rtol=1e-6,
        atol=1e-10,
    )
    # Các cột được sắp theo singular value giảm dần.
    np.testing.assert_allclose(
        np.linalg.norm(factor.T @ matrix, axis=1), [10.0, 8.0, 6.0], rtol=1e-6
    )
    np.testing.assert_array_equal(factor, fit_subspace(matrix, k=3, seed=7))


def test_partial_branch_is_actually_used(monkeypatch):
    calls = []
    original = subspace.svds

    def spy(*args, **kwargs):
        calls.append(kwargs["solver"])
        return original(*args, **kwargs)

    monkeypatch.setattr(subspace, "svds", spy)
    fit_subspace(matrix_with_spectrum(100, 80, [5.0, 3.0, 1.0]), k=2)
    fit_subspace(np.diag([3.0, 1.0]), k=1)
    assert calls == ["propack"]


def test_input_is_not_modified():
    matrix = matrix_with_spectrum(100, 80, [5.0, 3.0, 1.0])
    original = matrix.copy()
    fit_subspace(matrix, k=2)
    np.testing.assert_array_equal(matrix, original)


@pytest.mark.parametrize(
    "matrix",
    [
        np.zeros(3),
        np.zeros((0, 3)),
        np.zeros((3, 0)),
        np.zeros((2, 2, 2)),
        sparse.csr_array(np.eye(3)),
        [[1.0, 0.0], [0.0, 1.0]],
        np.eye(2, dtype=complex),
    ],
)
def test_invalid_matrix(matrix):
    with pytest.raises(ValueError, match="propagated_features"):
        fit_subspace(matrix, k=1)


@pytest.mark.parametrize("value", [np.nan, np.inf, -np.inf])
def test_non_finite_matrix(value):
    matrix = np.eye(3)
    matrix[0, 0] = value
    with pytest.raises(ValueError, match="propagated_features.*finite"):
        fit_subspace(matrix, k=1)


@pytest.mark.parametrize("k", [0, -1, 3, 1.0, True, None])
def test_invalid_k(k):
    with pytest.raises(ValueError, match=r"\bk\b"):
        fit_subspace(np.diag([3.0, 1.0]), k=k)


@pytest.mark.parametrize("seed", [-1, 1.5, True, None])
def test_invalid_seed(seed):
    with pytest.raises(ValueError, match="seed"):
        fit_subspace(np.diag([3.0, 1.0]), k=1, seed=seed)


@pytest.mark.parametrize("shape, k", [((3, 3), 1), ((100, 80), 2)])
def test_zero_matrix(shape, k):
    with pytest.raises(ValueError, match="numerical rank"):
        fit_subspace(np.zeros(shape), k=k)


def test_deficient_rank_dense_branch():
    with pytest.raises(ValueError, match="numerical rank"):
        fit_subspace(np.diag([3.0, 1.0, 0.0]), k=3)


@pytest.mark.parametrize("seed", range(10))
@pytest.mark.parametrize("k", [2, 3])
def test_rank_one_partial_branch_is_rejected(k, seed):
    # Ở ca này PROPACK trả singular value giả (xem research.md).
    matrix = matrix_with_spectrum(200, 100, [5.0])
    with pytest.raises(ValueError, match="numerical rank"):
        fit_subspace(matrix, k=k, seed=seed)


def test_badly_deficient_rank_keeps_solver_cause():
    matrix = matrix_with_spectrum(100, 80, [5.0, 3.0])
    with pytest.raises(RuntimeError, match="solver") as caught:
        fit_subspace(matrix, k=10)
    assert isinstance(caught.value.__cause__, np.linalg.LinAlgError)


def _fake_svds(factor, values):
    def fake(*args, **kwargs):
        return factor, np.array(values), None

    return fake


def test_non_orthonormal_solver_output(monkeypatch):
    matrix = np.eye(100, 80)
    factor = np.eye(100, 2)
    factor[0, 1] = 0.5
    monkeypatch.setattr(subspace, "svds", _fake_svds(factor, [1.0, 1.0]))
    with pytest.raises(RuntimeError, match="orthonormal"):
        fit_subspace(matrix, k=2)


def test_non_finite_solver_output(monkeypatch):
    matrix = np.eye(100, 80)
    factor = np.full((100, 2), np.nan)
    monkeypatch.setattr(subspace, "svds", _fake_svds(factor, [1.0, 1.0]))
    with pytest.raises(RuntimeError, match="finite"):
        fit_subspace(matrix, k=2)


def test_dense_solver_failure(monkeypatch):
    def fail(*args, **kwargs):
        raise np.linalg.LinAlgError("no convergence")

    monkeypatch.setattr(subspace.np.linalg, "svd", fail)
    with pytest.raises(RuntimeError, match="solver") as caught:
        fit_subspace(np.diag([3.0, 1.0]), k=1)
    assert isinstance(caught.value.__cause__, np.linalg.LinAlgError)


def test_graph_to_subspace():
    adjacency = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
    features = np.array([[2.0], [0.0], [4.0]])
    propagated = propagate_features(adjacency, features, p=1)
    factor = fit_subspace(propagated, k=1)
    assert factor.shape == (3, 1)
    assert_orthonormal(factor)
    np.testing.assert_allclose(factor @ (factor.T @ propagated), propagated, **TOL)
