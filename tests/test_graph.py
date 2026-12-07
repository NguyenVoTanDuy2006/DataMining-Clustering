"""Test chuẩn hóa có self-loop và lan truyền đặc trưng p lượt."""

import numpy as np
import pytest
from scipy import sparse

from graph import propagate_features

TOL = {"rtol": 1e-8, "atol": 1e-10}
MODES = ["symmetric", "random_walk"]


def path_graph():
    """Đồ thị đường thẳng 1-2-3 với một cột đặc trưng."""
    adjacency = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], dtype=float)
    features = np.array([[2.0], [0.0], [4.0]])
    return adjacency, features


def reference_operator(adjacency, normalization):
    """Toán tử chuẩn hóa dạng dense của A + I, tính độc lập với module để đối chiếu."""
    loops = adjacency + np.eye(len(adjacency))
    degree = loops.sum(axis=1)
    if normalization == "symmetric":
        return loops / np.sqrt(np.outer(degree, degree))
    return loops / degree[:, None]


@pytest.mark.parametrize("fmt", [np.asarray, sparse.csr_array, sparse.coo_matrix])
@pytest.mark.parametrize(
    "normalization, expected",
    [("symmetric", [1.0, 6.0 / np.sqrt(6.0), 2.0]), ("random_walk", [1.0, 2.0, 2.0])],
)
def test_one_hop_matches_hand_computation(fmt, normalization, expected):
    adjacency, features = path_graph()
    result = propagate_features(
        fmt(adjacency), features, p=1, normalization=normalization
    )
    assert type(result) is np.ndarray
    assert result.dtype == np.float64
    np.testing.assert_allclose(result, np.array(expected)[:, None], **TOL)


def test_symmetric_is_default():
    adjacency, features = path_graph()
    np.testing.assert_allclose(
        propagate_features(adjacency, features, p=1),
        propagate_features(adjacency, features, p=1, normalization="symmetric"),
        **TOL,
    )


@pytest.mark.parametrize("normalization", MODES)
def test_two_hops_match_reference_operator(normalization):
    adjacency, features = path_graph()
    operator = reference_operator(adjacency, normalization)
    result = propagate_features(adjacency, features, p=2, normalization=normalization)
    np.testing.assert_allclose(result, operator @ operator @ features, **TOL)


def test_zero_hops_returns_independent_float_copy():
    adjacency, _ = path_graph()
    features = np.array([[2, 1], [0, 3], [4, 5]])
    result = propagate_features(adjacency, features, p=0)
    assert result.dtype == np.float64
    np.testing.assert_array_equal(result, features)
    assert not np.shares_memory(result, features)


def test_zero_hops_copies_float_features():
    adjacency, features = path_graph()
    assert not np.shares_memory(
        propagate_features(adjacency, features, p=0), features
    )


@pytest.mark.parametrize("normalization", MODES)
def test_isolated_node_keeps_its_features(normalization):
    adjacency = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
    features = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
    result = propagate_features(adjacency, features, p=3, normalization=normalization)
    np.testing.assert_allclose(result[2], features[2], **TOL)


@pytest.mark.parametrize("normalization", MODES)
def test_existing_self_loop_is_incremented(normalization):
    adjacency = np.array([[1.0, 2.0], [2.0, 0.0]])
    features = np.array([[1.0], [3.0]])
    result = propagate_features(adjacency, features, p=1, normalization=normalization)
    expected = reference_operator(adjacency, normalization) @ features
    np.testing.assert_allclose(result, expected, **TOL)


@pytest.mark.parametrize("fmt", [np.array, sparse.csr_array, sparse.csr_matrix])
def test_inputs_are_not_modified(fmt):
    adjacency, features = path_graph()
    given = fmt(adjacency)
    original_features = features.copy()
    propagate_features(given, features, p=2)
    dense = given.toarray() if sparse.issparse(given) else given
    np.testing.assert_array_equal(dense, adjacency)
    np.testing.assert_array_equal(features, original_features)


def test_sparse_duplicate_entries_are_summed_without_touching_input():
    adjacency = sparse.csr_array(
        (np.array([0.5, 0.5, 1.0]), np.array([1, 1, 0]), np.array([0, 2, 3])),
        shape=(2, 2),
    )
    features = np.array([[1.0], [3.0]])
    result = propagate_features(adjacency, features, p=1)
    np.testing.assert_allclose(result, [[2.0], [2.0]], **TOL)
    assert adjacency.nnz == 3


def _nan_adjacency():
    adjacency, _ = path_graph()
    adjacency[0, 1] = adjacency[1, 0] = np.nan
    return adjacency


def _inf_adjacency():
    adjacency, _ = path_graph()
    adjacency[0, 1] = adjacency[1, 0] = np.inf
    return adjacency


@pytest.mark.parametrize("p", [0, 1])
@pytest.mark.parametrize(
    "adjacency, message",
    [
        (np.zeros((3, 2)), "adjacency"),
        (np.zeros(3), "adjacency"),
        (np.zeros((0, 0)), "adjacency"),
        (np.array([[0, 1, 0], [0, 0, 0], [0, 0, 0]]), "adjacency.*symmetric"),
        (np.array([[0, -1, 0], [-1, 0, 0], [0, 0, 0]]), "adjacency.*negative"),
        (_nan_adjacency(), "adjacency.*finite"),
        (sparse.csr_array(_inf_adjacency()), "adjacency.*finite"),
        (np.eye(3, dtype=complex), "adjacency.*real"),
        ([[0, 1], [1, 0]], "adjacency"),
    ],
)
def test_invalid_adjacency(adjacency, message, p):
    _, features = path_graph()
    with pytest.raises(ValueError, match=message):
        propagate_features(adjacency, features, p=p)


@pytest.mark.parametrize("p", [0, 1])
@pytest.mark.parametrize(
    "features, message",
    [
        (np.zeros(3), "features"),
        (np.zeros((2, 1)), "features"),
        (np.zeros((3, 0)), "features"),
        (np.array([[1.0], [np.nan], [0.0]]), "features.*finite"),
        (np.array([[1.0], [-np.inf], [0.0]]), "features.*finite"),
        (np.ones((3, 1), dtype=complex), "features.*real"),
        (sparse.csr_array(np.ones((3, 1))), "features"),
    ],
)
def test_invalid_features(features, message, p):
    adjacency, _ = path_graph()
    with pytest.raises(ValueError, match=message):
        propagate_features(adjacency, features, p=p)


@pytest.mark.parametrize("p", [-1, 1.5, True, None])
def test_invalid_p(p):
    adjacency, features = path_graph()
    with pytest.raises(ValueError, match=r"\bp\b"):
        propagate_features(adjacency, features, p=p)


@pytest.mark.parametrize("p", [0, 1])
@pytest.mark.parametrize("normalization", ["left", None, ["symmetric"]])
def test_invalid_normalization(normalization, p):
    adjacency, features = path_graph()
    with pytest.raises(ValueError, match="normalization"):
        propagate_features(adjacency, features, p=p, normalization=normalization)


def test_degree_overflow_is_a_runtime_error():
    huge = np.finfo(float).max
    adjacency = np.full((3, 3), huge)
    _, features = path_graph()
    with pytest.raises(RuntimeError, match="degree"):
        propagate_features(adjacency, features, p=1)
