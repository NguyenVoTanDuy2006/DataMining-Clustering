"""Kiểm thử cho module độ đo phân cụm (src/metrics.py)."""

from __future__ import annotations

import numpy as np
import pytest

from metrics import clustering_accuracy, evaluate, format_metrics_pct


def test_perfect_clustering_and_label_permutation_invariance():
    y_true = np.array([0, 0, 0, 1, 1, 2, 2, 2])
    y_perm = np.array([2, 2, 2, 0, 0, 1, 1, 1])

    scores = evaluate(y_true, y_perm)
    assert set(scores.keys()) == {"acc", "nmi", "ari"}
    assert scores["acc"] == pytest.approx(1.0)
    assert scores["nmi"] == pytest.approx(1.0)
    assert scores["ari"] == pytest.approx(1.0)


def test_acc_handles_fewer_and_more_predicted_clusters():
    y_true = np.array([0, 0, 1, 1, 2, 2])
    # Dự đoán chỉ có 2 cụm (gộp cụm 1 và 2): ghép tốt nhất 4/6 đúng
    y_fewer = np.array([5, 5, 9, 9, 9, 9])
    assert clustering_accuracy(y_true, y_fewer) == pytest.approx(4 / 6)

    # Dự đoán chia nhỏ cụm 0 thành 2 cụm khác nhau: ghép tốt nhất 5/6 đúng
    y_more = np.array([0, 3, 1, 1, 2, 2])
    assert clustering_accuracy(y_true, y_more) == pytest.approx(5 / 6)


def test_all_same_cluster_prediction():
    y_true = np.array([0, 0, 0, 1, 1, 2])
    y_pred = np.zeros_like(y_true)
    scores = evaluate(y_true, y_pred)
    assert scores["acc"] == pytest.approx(3 / 6)
    assert scores["nmi"] == pytest.approx(0.0)
    assert scores["ari"] == pytest.approx(0.0)


def test_known_hand_computed_case():
    y_true = np.array([0, 0, 0, 1, 1, 1])
    y_pred = np.array([1, 1, 0, 0, 0, 1])
    # 4/6 khớp khi ghép 1->0, 0->1
    scores = evaluate(y_true, y_pred)
    assert scores["acc"] == pytest.approx(4 / 6)
    assert 0.0 < scores["nmi"] < 1.0
    assert -1.0 <= scores["ari"] <= 1.0


def test_format_metrics_pct():
    formatted = format_metrics_pct({"acc": 0.9312, "nmi": 0.781, "ari": 0.8324}, decimals=1)
    assert formatted == {"acc": "93.1", "nmi": "78.1", "ari": "83.2"}


@pytest.mark.parametrize(
    "y_true, y_pred",
    [
        ([], []),
        ([0, 1], [0]),
        ([[0, 1]], [[0, 1]]),
        ([0.0, np.nan], [0, 1]),
        ([0, 1], [0.0, np.inf]),
    ],
)
def test_invalid_inputs_raise_value_error(y_true, y_pred):
    with pytest.raises(ValueError):
        evaluate(y_true, y_pred)
