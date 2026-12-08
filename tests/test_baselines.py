"""Kiểm thử các baseline trong src/baselines.py."""

from __future__ import annotations

import numpy as np
import pytest
from scipy import sparse

from baselines import kmeans_features, sgc_kmeans, spectral_graph
from metrics import evaluate


def _two_blob_graph():
    rng = np.random.default_rng(42)
    c0 = rng.normal(loc=-4.0, scale=0.3, size=(12, 4))
    c1 = rng.normal(loc=4.0, scale=0.3, size=(12, 4))
    features = np.vstack([c0, c1])
    labels = np.array([0] * 12 + [1] * 12)

    # Đồ thị hai thành phần liên thông theo đúng hai cụm
    rows, cols = [], []
    for offset in (0, 12):
        for i in range(offset, offset + 12):
            for j in range(i + 1, offset + 12):
                rows.extend((i, j))
                cols.extend((j, i))
    adj = sparse.csr_array(
        (np.ones(len(rows), dtype=np.float64), (rows, cols)), shape=(24, 24)
    )
    return adj, features, labels


def test_kmeans_features_recovers_well_separated_clusters_and_is_deterministic():
    _, features, y_true = _two_blob_graph()
    orig = features.copy()

    pred1 = kmeans_features(features, k=2, seed=0)
    pred2 = kmeans_features(features, k=2, seed=0)

    assert pred1.dtype == np.int64
    assert pred1.shape == (24,)
    np.testing.assert_array_equal(pred1, pred2)
    np.testing.assert_array_equal(features, orig)
    assert evaluate(y_true, pred1)["acc"] == pytest.approx(1.0)


def test_sgc_kmeans_improves_noisy_features_via_graph_propagation():
    adj, _, y_true = _two_blob_graph()
    rng = np.random.default_rng(7)
    # Đặc trưng nhiễu lớn nhưng trung bình theo cụm vẫn tách biệt nhẹ
    noisy = np.vstack([
        rng.normal(loc=-0.5, scale=1.2, size=(12, 6)),
        rng.normal(loc=0.5, scale=1.2, size=(12, 6)),
    ])
    original_adjacency = adj.copy()
    original_features = noisy.copy()
    pred_sgc = sgc_kmeans(adj, noisy, p=2, k=2, seed=0)
    repeated = sgc_kmeans(adj, noisy, p=2, k=2, seed=0)

    assert pred_sgc.dtype == np.int64
    assert pred_sgc.shape == (24,)
    np.testing.assert_array_equal(pred_sgc, repeated)
    np.testing.assert_array_equal(noisy, original_features)
    assert (adj != original_adjacency).nnz == 0
    assert evaluate(y_true, pred_sgc)["acc"] == pytest.approx(1.0)


def test_sgc_kmeans_p0_matches_kmeans_features():
    adj, features, _ = _two_blob_graph()
    pred_km = kmeans_features(features, k=2, seed=3, n_init=5)
    pred_sgc0 = sgc_kmeans(adj, features, p=0, k=2, seed=3, n_init=5)
    np.testing.assert_array_equal(pred_km, pred_sgc0)


@pytest.mark.parametrize("bad_k", [0, -1, 25, True, 1.5])
def test_kmeans_invalid_k_raises(bad_k):
    _, features, _ = _two_blob_graph()
    with pytest.raises(ValueError):
        kmeans_features(features, k=bad_k, seed=0)


@pytest.mark.parametrize("bad_seed", [-1, True, 0.5])
def test_kmeans_invalid_seed_raises(bad_seed):
    _, features, _ = _two_blob_graph()
    with pytest.raises(ValueError):
        kmeans_features(features, k=2, seed=bad_seed)


def test_kmeans_rejects_sparse_or_nonfinite_features():
    _, features, _ = _two_blob_graph()
    with pytest.raises(ValueError):
        kmeans_features(sparse.csr_array(features), k=2, seed=0)
    bad = features.copy()
    bad[0, 0] = np.nan
    with pytest.raises(ValueError):
        kmeans_features(bad, k=2, seed=0)


def test_spectral_graph_uses_adjacency_and_preserves_input():
    adjacency, _, labels = _two_blob_graph()
    original = adjacency.copy()
    with pytest.warns(UserWarning, match="not fully connected"):
        predicted = spectral_graph(adjacency, k=2, seed=0)
    with pytest.warns(UserWarning, match="not fully connected"):
        repeated = spectral_graph(adjacency, k=2, seed=0)

    assert predicted.shape == labels.shape
    assert predicted.dtype == np.int64
    assert evaluate(labels, predicted)["acc"] == pytest.approx(1.0)
    np.testing.assert_array_equal(predicted, repeated)
    assert (adjacency != original).nnz == 0


def test_spectral_graph_handles_boundary_cluster_counts():
    adjacency = sparse.csr_array((3, 3))
    np.testing.assert_array_equal(spectral_graph(adjacency, k=1), [0, 0, 0])
    np.testing.assert_array_equal(spectral_graph(adjacency, k=3), [0, 1, 2])
    with pytest.raises(ValueError, match="k must be"):
        spectral_graph(adjacency, k=4)


def test_spectral_graph_rejects_off_diagonal_degree_overflow():
    adjacency = np.full((4, 4), 1e308)
    np.fill_diagonal(adjacency, 0.0)

    with pytest.raises(RuntimeError, match="degree must be finite"):
        spectral_graph(adjacency, k=2)


def test_spectral_graph_ignores_large_self_loops():
    adjacency, _, labels = _two_blob_graph()
    weighted = adjacency.copy()
    weighted.setdiag(1e308)

    with pytest.warns(UserWarning, match="not fully connected"):
        predicted = spectral_graph(weighted, k=2, seed=0)

    assert evaluate(labels, predicted)["acc"] == pytest.approx(1.0)
    np.testing.assert_array_equal(weighted.diagonal(), np.full(labels.shape, 1e308))
