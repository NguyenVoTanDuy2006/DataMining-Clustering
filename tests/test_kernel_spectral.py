"""Compare the production kernel and spectral embedding with dense references."""

import numpy as np
import pytest

from kernel import affinity_degree, feature_map
from spectral import spectral_embedding


@pytest.mark.parametrize("bias", [0.0, 1 / np.sqrt(2)])
@pytest.mark.parametrize("normalize", [True, False])
def test_embedding_matches_dense_affinity(bias, normalize):
    u, _ = np.linalg.qr(np.random.default_rng(41).normal(size=(32, 3)))
    q = feature_map(u, bias=bias)
    affinity = (u @ u.T + bias)**2
    degree = affinity.sum(axis=1)
    assert q.shape == (32, 10)
    np.testing.assert_allclose(q @ q.T, affinity, atol=1e-13)
    np.testing.assert_allclose(affinity_degree(q), degree, atol=1e-13)

    if normalize:
        affinity = affinity / np.sqrt(np.outer(degree, degree))
    _, vectors = np.linalg.eigh(affinity)
    expected = vectors[:, -4:-1]
    actual = spectral_embedding(q, k=3, normalize_affinity=normalize)
    assert actual.shape == expected.shape
    np.testing.assert_allclose(actual @ actual.T, expected @ expected.T, atol=1e-12)


def test_zero_degree_blocks_only_normalized_path():
    q = feature_map(np.vstack([np.eye(2), [0.0, 0.0]]), bias=0)
    with pytest.raises(ValueError, match="degree"):
        spectral_embedding(q, k=1)
    assert spectral_embedding(q, k=1, normalize_affinity=False).shape == (3, 1)


def test_insufficient_rank_is_rejected():
    with pytest.raises(ValueError, match="rank"):
        spectral_embedding(np.ones((4, 4)), k=2)


@pytest.mark.parametrize("value", [np.nan, np.inf])
def test_nonfinite_input_is_rejected(value):
    with pytest.raises(ValueError, match="finite"):
        feature_map([[value]], bias=0)
    with pytest.raises(ValueError, match="finite"):
        spectral_embedding([[1, 0], [0, value]], k=1)
