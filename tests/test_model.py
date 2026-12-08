"""Test mô hình SAGSC: đường ghép đầy đủ, cấu hình và các tình huống lỗi."""

import numpy as np
import pytest
from scipy import sparse
from sklearn.metrics import adjusted_rand_score

from model import DEFAULT_BIAS, fit_predict

CONFIGS = {
    "full": {},
    "no_bias": {"bias": 0.0},
    "no_affinity_norm": {"normalize_affinity": False},
    "random_walk": {"graph_normalization": "random_walk"},
}


def planted_graph(n_per_cluster=20, clusters=3, seed=0):
    """Đồ thị khối: cạnh dày trong cụm, thưa giữa cụm, đặc trưng lệch theo cụm."""
    rng = np.random.default_rng(seed)
    truth = np.repeat(np.arange(clusters), n_per_cluster)
    n = len(truth)
    same = truth[:, None] == truth[None, :]
    upper = np.triu(rng.random((n, n)) < np.where(same, 0.5, 0.02), k=1)
    adjacency = (upper | upper.T).astype(float)
    centers = 3.0 * rng.standard_normal((clusters, 8))
    features = centers[truth] + rng.standard_normal((n, 8))
    return adjacency, features, truth


def dense_reference_embedding(adjacency, features, *, k, p, bias, normalize):
    """Pipeline dense độc lập: dựng S, C, M tường minh và lấy vector riêng."""
    loops = adjacency + np.eye(len(adjacency))
    degree = loops.sum(axis=1)
    operator = loops / np.sqrt(np.outer(degree, degree))
    propagated = np.linalg.matrix_power(operator, p) @ features
    u = np.linalg.svd(propagated, full_matrices=False)[0][:, :k]
    affinity = (u @ u.T + bias) ** 2
    if normalize:
        row_sums = affinity.sum(axis=1)
        affinity = affinity / np.sqrt(np.outer(row_sums, row_sums))
    vectors = np.linalg.eigh(affinity)[1]
    return vectors[:, -(k + 1) : -1]


@pytest.mark.parametrize("name", CONFIGS)
def test_recovers_planted_clusters(name):
    adjacency, features, truth = planted_graph()
    labels, embedding = fit_predict(adjacency, features, {"k": 3, "p": 2, **CONFIGS[name]})
    assert adjusted_rand_score(truth, labels) == pytest.approx(1.0)
    assert embedding.shape == (60, 3)


def test_output_contract():
    adjacency, features, _ = planted_graph()
    labels, embedding = fit_predict(sparse.csr_array(adjacency), features, {"k": 3, "p": 1})
    assert labels.shape == (60,) and labels.dtype == np.int64
    assert set(labels) == {0, 1, 2}
    assert embedding.shape == (60, 3) and embedding.dtype == np.float64
    assert np.isfinite(embedding).all()


@pytest.mark.parametrize("bias", [0.0, DEFAULT_BIAS])
@pytest.mark.parametrize("normalize", [True, False])
def test_embedding_matches_dense_reference(bias, normalize):
    adjacency, features, _ = planted_graph(n_per_cluster=15, clusters=3, seed=3)
    config = {"k": 3, "p": 2, "bias": bias, "normalize_affinity": normalize}
    _, embedding = fit_predict(adjacency, features, config)
    expected = dense_reference_embedding(
        adjacency, features, k=3, p=2, bias=bias, normalize=normalize
    )
    # So sánh không gian con sinh bởi các cột, bỏ qua dấu và phép quay.
    np.testing.assert_allclose(embedding @ embedding.T, expected @ expected.T, atol=1e-8)


def test_same_seed_is_deterministic_and_inputs_unchanged():
    adjacency, features, _ = planted_graph()
    adjacency_before, features_before = adjacency.copy(), features.copy()
    config = {"k": 3, "p": 2, "seed": 4}
    first = fit_predict(adjacency, features, config)
    second = fit_predict(adjacency, features, config)
    np.testing.assert_array_equal(first[0], second[0])
    np.testing.assert_array_equal(first[1], second[1])
    np.testing.assert_array_equal(adjacency, adjacency_before)
    np.testing.assert_array_equal(features, features_before)


def test_ablation_settings_change_the_embedding():
    adjacency, features, _ = planted_graph()
    base = fit_predict(adjacency, features, {"k": 3, "p": 2})[1]
    for name in ("no_bias", "no_affinity_norm", "random_walk"):
        other = fit_predict(adjacency, features, {"k": 3, "p": 2, **CONFIGS[name]})[1]
        assert np.abs(other @ other.T - base @ base.T).max() > 1e-6, name


@pytest.mark.parametrize(
    "config, message",
    [
        ("k=3", "mapping"),
        ({"p": 2}, "missing.*k"),
        ({"k": 3}, "missing.*p"),
        ({"k": 3, "p": 2, "extra": 1}, "unknown"),
        ({"k": 0, "p": 2}, r"\bk\b"),
        ({"k": 3, "p": -1}, r"\bp\b"),
        ({"k": 3, "p": 2, "seed": -1}, "seed"),
        ({"k": 3, "p": 2, "bias": -1.0}, "bias"),
        ({"k": 3, "p": 2, "graph_normalization": "left"}, "graph_normalization"),
        ({"k": 3, "p": 2, "normalize_affinity": "yes"}, "normalize_affinity"),
        ({"k": 3, "p": 2, "n_init": 0}, "n_init"),
    ],
)
def test_invalid_config(config, message):
    adjacency, features, _ = planted_graph()
    with pytest.raises(ValueError, match=message):
        fit_predict(adjacency, features, config)


def test_k_larger_than_numerical_rank_is_an_error():
    adjacency, _, _ = planted_graph()
    constant_rows = np.ones((60, 1)) @ np.arange(1.0, 9.0)[None, :]
    with pytest.raises(ValueError, match="rank"):
        fit_predict(adjacency, constant_rows, {"k": 3, "p": 2})


def test_zero_degree_affinity_is_an_error_only_without_bias():
    adjacency, features, _ = planted_graph()
    n = len(adjacency)
    # Thêm một node cô lập có đặc trưng 0: hàng tương ứng của H và U bằng 0.
    padded = np.zeros((n + 1, n + 1))
    padded[:n, :n] = adjacency
    padded_features = np.vstack([features, np.zeros(features.shape[1])])
    with pytest.raises(ValueError, match="degree"):
        fit_predict(padded, padded_features, {"k": 3, "p": 2, "bias": 0.0})
    labels, _ = fit_predict(padded, padded_features, {"k": 3, "p": 2})
    assert labels.shape == (n + 1,)


def test_invalid_graph_input_is_reported():
    adjacency, features, _ = planted_graph()
    adjacency[0, 1] = 1.0
    adjacency[1, 0] = 0.0
    with pytest.raises(ValueError, match="symmetric"):
        fit_predict(adjacency, features, {"k": 3, "p": 2})
