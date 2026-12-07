"""Kiểm thử cho runner dùng chung (src/runner.py)."""

from __future__ import annotations

import numpy as np
import pytest
from scipy import sparse

from data import DatasetBundle
from runner import aggregate_runs, load_experiments_config, run_single


def _toy_bundle() -> DatasetBundle:
    rng = np.random.default_rng(123)
    features = np.vstack([
        rng.normal(-3.0, 0.2, size=(10, 4)),
        rng.normal(3.0, 0.2, size=(10, 4)),
    ])
    labels = np.array([0] * 10 + [1] * 10, dtype=np.int64)
    rows, cols = [], []
    for base in (0, 10):
        for i in range(base, base + 10):
            for j in range(i + 1, base + 10):
                rows.extend((i, j))
                cols.extend((j, i))
    adj = sparse.csr_array((np.ones(len(rows)), (rows, cols)), shape=(20, 20))
    return DatasetBundle(
        name="toy",
        adjacency=adj,
        features=features,
        labels=labels,
        n_clusters=2,
        checksum="toy_sha",
        metadata={"preprocessing_version": "1.0"},
    )


def test_run_single_succeeds_and_resumes_without_rerunning(tmp_path):
    cfg = load_experiments_config()
    bundle = _toy_bundle()
    calls = {"count": 0}

    def fake_method(method, b, **kwargs):
        calls["count"] += 1
        return b.labels.copy()

    rec1 = run_single(
        bundle,
        experiment="E1",
        stage="final",
        method="kmeans",
        variant="full",
        seed=0,
        p=None,
        k=2,
        bias=None,
        graph_normalization=None,
        normalize_affinity=None,
        n_init=5,
        config=cfg,
        out_dir=tmp_path,
        resume=True,
        wandb_mode="disabled",
        method_fn=fake_method,
    )
    assert rec1["status"] == "succeeded"
    assert rec1["acc"] == pytest.approx(1.0)
    assert rec1["runtime_s"] >= 0.0
    assert calls["count"] == 1

    # Gọi lại với resume=True phải trả kết quả cũ mà không gọi fake_method thêm lần nữa
    rec2 = run_single(
        bundle,
        experiment="E1",
        stage="final",
        method="kmeans",
        variant="full",
        seed=0,
        p=None,
        k=2,
        bias=None,
        graph_normalization=None,
        normalize_affinity=None,
        n_init=5,
        config=cfg,
        out_dir=tmp_path,
        resume=True,
        wandb_mode="disabled",
        method_fn=fake_method,
    )
    assert rec2["run_key"] == rec1["run_key"]
    assert calls["count"] == 1


def test_run_single_records_failure_without_crashing(tmp_path):
    cfg = load_experiments_config()
    bundle = _toy_bundle()

    def failing_method(*args, **kwargs):
        raise RuntimeError("rank deficient")

    rec = run_single(
        bundle,
        experiment="E1",
        stage="final",
        method="sagsc",
        variant="full",
        seed=0,
        p=2,
        k=2,
        bias=0.7071,
        graph_normalization="symmetric",
        normalize_affinity=True,
        n_init=20,
        config=cfg,
        out_dir=tmp_path,
        resume=False,
        wandb_mode="disabled",
        method_fn=failing_method,
    )
    assert rec["status"] == "failed"
    assert "RuntimeError: rank deficient" in rec["error_message"]
    assert rec["acc"] is None
    assert rec["runtime_s"] is None


def test_aggregate_runs_ignores_failed_runs():
    records = [
        {"experiment": "E1", "dataset": "dblp", "method": "kmeans", "variant": "full", "status": "succeeded", "acc": 0.6, "nmi": 0.4, "ari": 0.3, "runtime_s": 0.5},
        {"experiment": "E1", "dataset": "dblp", "method": "kmeans", "variant": "full", "status": "succeeded", "acc": 0.8, "nmi": 0.6, "ari": 0.5, "runtime_s": 1.5},
        {"experiment": "E1", "dataset": "dblp", "method": "kmeans", "variant": "full", "status": "failed", "acc": None, "nmi": None, "ari": None, "runtime_s": None},
    ]
    agg = aggregate_runs(records)
    assert len(agg) == 1
    row = agg[0]
    assert row["n_runs"] == 2
    assert row["acc_mean_pct"] == pytest.approx(70.0)
    assert row["runtime_mean_s"] == pytest.approx(1.0)
