"""Kiểm thử cho module tracking, config và paper reference."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import pytest

from tracking import (
    collect_environment,
    load_runs,
    log_to_wandb,
    make_run_key,
    rebuild_csv_summary,
    save_run,
    utc_now_iso,
)


def _sample_record(**overrides):
    key = make_run_key(
        experiment="E1",
        stage="final",
        dataset="dblp",
        checksum="abc123",
        preprocessing_version="1.0",
        method="kmeans",
        variant="full",
        seed=0,
        p=None,
        k=4,
        b=None,
        graph_normalization=None,
        normalize_affinity=None,
        n_init=20,
    )
    rec = {
        "run_key": key,
        "timestamp_utc": utc_now_iso(),
        "experiment": "E1",
        "stage": "final",
        "dataset": "dblp",
        "checksum": "abc123",
        "method": "kmeans",
        "variant": "full",
        "seed": 0,
        "p": None,
        "k": 4,
        "b": None,
        "graph_normalization": None,
        "normalize_affinity": None,
        "solver": "sklearn_kmeans_lloyd",
        "n_init": 20,
        "status": "succeeded",
        "error_message": None,
        "commit": "deadbeef",
        "environment": {"python": "3.12"},
        "acc": 0.68,
        "nmi": 0.37,
        "ari": 0.31,
        "runtime_s": 0.42,
        "wandb_id": None,
        "source_id": key,
    }
    rec.update(overrides)
    return rec


def test_experiments_config_and_paper_reference_files_are_valid():
    cfg = json.loads(Path("configs/experiments.json").read_text(encoding="utf-8"))
    assert cfg["seeds"] == list(range(10))
    assert cfg["datasets"]["cora"] == {"k": 7, "p": 2}
    assert cfg["datasets"]["wiki"] == {"k": 17, "p": 4}
    assert cfg["experiments"]["E1"]["expected_runs"] == 120
    assert cfg["experiments"]["E4"]["expected_runs"] == 40

    with Path("results/tables/paper_reference.csv").open("r", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 12  # 3 datasets x 4 methods
    sagsc_dblp = next(r for r in rows if r["dataset"] == "dblp" and r["method"] == "sagsc")
    assert float(sagsc_dblp["acc_mean_pct"]) == pytest.approx(93.1)
    assert float(sagsc_dblp["runtime_mean_s"]) == pytest.approx(0.18)


def test_make_run_key_is_deterministic_and_sensitive_to_seed_and_config():
    k1 = make_run_key(
        experiment="E1",
        stage="final",
        dataset="DBLP",
        checksum="abc",
        preprocessing_version="1.0",
        method="sgc_kmeans",
        variant="full",
        seed=0,
        p=2,
        k=4,
    )
    k2 = make_run_key(
        experiment="E1",
        stage="final",
        dataset="dblp",
        checksum="abc",
        preprocessing_version="1.0",
        method="sgc_kmeans",
        variant="full",
        seed=0,
        p=2,
        k=4,
    )
    k3 = make_run_key(
        experiment="E1",
        stage="final",
        dataset="dblp",
        checksum="abc",
        preprocessing_version="1.0",
        method="sgc_kmeans",
        variant="full",
        seed=1,
        p=2,
        k=4,
    )
    assert k1 == k2
    assert k1 != k3


def test_save_load_and_rebuild_csv_including_failed_runs(tmp_path):
    rec_ok = _sample_record()
    rec_fail = _sample_record(
        run_key="E1_final_dblp_kmeans_full_s1_failed",
        seed=1,
        status="failed",
        error_message="simulated failure",
        acc=None,
        nmi=None,
        ari=None,
        runtime_s=None,
    )
    rec_pilot = _sample_record(
        run_key="E1_pilot_dblp_kmeans_full_s0_pilot",
        stage="pilot",
    )

    p1 = save_run(rec_ok, out_dir=tmp_path)
    save_run(rec_fail, out_dir=tmp_path)
    save_run(rec_pilot, out_dir=tmp_path)

    assert p1.exists()
    assert len(load_runs(tmp_path, stage="final")) == 2
    assert len(load_runs(tmp_path, stage="final", status="succeeded")) == 1
    assert len(load_runs(tmp_path, stage="pilot")) == 1

    csv_path = rebuild_csv_summary(
        tmp_path, tmp_path / "summary.csv", stage="final"
    )
    with csv_path.open("r", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 2
    failed_row = next(r for r in rows if r["status"] == "failed")
    assert failed_row["error_message"] == "simulated failure"


def test_save_run_rejects_missing_required_fields(tmp_path):
    with pytest.raises(ValueError, match="missing required fields"):
        save_run({"run_key": "incomplete"}, out_dir=tmp_path)


def test_collect_environment_contains_hardware_and_blas():
    env = collect_environment()
    assert "hardware" in env
    assert env["hardware"]["cpu_count_logical"] >= 1
    assert "blas_threads" in env
    assert "libraries" in env
    assert "commit" in env


def test_log_to_wandb_disabled_returns_none():
    run_id, err = log_to_wandb(_sample_record(), mode="disabled")
    assert run_id is None
    assert err is None
