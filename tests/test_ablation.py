"""Check that ablation analysis only compares compatible Full runs."""

import pandas as pd
import pytest

from ablation import pair_ablation_runs
from runner import load_experiments_config


@pytest.mark.parametrize("variant", ["ab1_no_bias", "ab2_no_affinity_norm", "ab3_random_walk"])
def test_pair_ablation_uses_only_matching_successful_runs(variant):
    config = load_experiments_config()
    base = {
        "experiment": "E1", "stage": "final", "status": "succeeded", "method": "sagsc",
        "variant": "full", "dataset": "acm", "seed": 0, "checksum": "acm-data",
        "commit": "locked-commit", "p": 2, "k": 3, "solver": "propack", "n_init": 20,
        "b": config["variants"]["full"]["bias"], "normalize_affinity": "True",
        "graph_normalization": "symmetric", "run_key": "full", "wandb_id": "full-id",
        "acc": 0.6, "nmi": 0.5, "ari": 0.4, "runtime_s": 0.3,
    }
    settings = config["variants"][variant]
    treatment = {
        **base, "experiment": "E3", "variant": variant, "acc": 0.7,
        "b": settings["bias"], "normalize_affinity": settings["normalize_affinity"],
        "graph_normalization": settings["graph_normalization"], "runtime_s": 0.4,
        "run_key": "treatment", "wandb_id": "treatment-id",
    }
    runs = pd.DataFrame([
        base, treatment,
        {**base, "seed": 1, "run_key": "full-1"},
        {**treatment, "seed": 1, "commit": "other-commit", "run_key": "wrong-commit"},
        {**base, "seed": 2, "run_key": "full-2"},
        {**treatment, "seed": 2, "status": "failed", "run_key": "failed"},
        {**base, "seed": 3, "run_key": "full-3"},
        {**treatment, "seed": 3, "checksum": "other-data", "run_key": "wrong-checksum"},
        {**base, "seed": 4, "run_key": "full-4"},
        {**treatment, "seed": 4, "p": 3, "run_key": "wrong-config"},
        {**treatment, "stage": "pilot", "run_key": "pilot"},
    ])

    coverage, pairs = pair_ablation_runs(runs, config, variant=variant)

    assert coverage.loc["acm"].to_dict() == {"Full seeds": 5, "Ablation seeds": 3, "Paired seeds": 1}
    assert coverage.loc["wiki"].sum() == 0
    assert pairs["run_key_full"].tolist() == ["full"]
    assert pairs["run_key_ablation"].tolist() == ["treatment"]
    assert pairs["delta_acc"].iloc[0] == pytest.approx(0.1)
    assert pairs["runtime_s_full"].iloc[0] == pytest.approx(0.3)
    assert pairs["runtime_s_ablation"].iloc[0] == pytest.approx(0.4)
