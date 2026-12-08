"""Match SAGSC ablation results to comparable Full runs for notebook analysis."""

from pathlib import Path

import numpy as np
import pandas as pd

QUALITY_METRICS = ("acc", "nmi", "ari")
VARIANT_COLUMNS = {
    "bias": "b",
    "normalize_affinity": "normalize_affinity",
    "graph_normalization": "graph_normalization",
}
PAIR_LABELS = {
    "ab1_no_bias": "AB1",
    "ab2_no_affinity_norm": "AB2",
    "ab3_random_walk": "AB3",
}


def load_final_ablation_runs(variant: str, results_root: Path = Path("results")) -> pd.DataFrame:
    """Select the exact Full and variant runs recorded in the final pairing evidence.

    Use both run key and commit. The original AB3 ACM Full shares run keys
    with the new E1 ACM benchmark but was run at a different commit.
    """
    tables = results_root / "tables"
    recorded = pd.read_csv(tables / "e3_paired_deltas.csv")
    recorded = recorded.loc[recorded["ablation"].eq(PAIR_LABELS[variant])]
    if recorded.empty or recorded.duplicated(["dataset", "seed"]).any():
        raise ValueError(f"Missing or duplicate recorded pairs for {variant}")

    runs = pd.read_csv(tables / "runs_summary.csv")
    if variant == "ab3_random_walk":
        legacy = pd.read_csv(
            results_root / "evidence/e3/full-controls/acm/ab3_legacy_full.csv"
        )
        runs = pd.concat([runs, legacy], ignore_index=True)
    selected = []
    for arm in ("full", "ablation"):
        keys = recorded[[f"run_key_{arm}", "commit"]].rename(
            columns={f"run_key_{arm}": "run_key"}
        )
        matching = keys.merge(runs, how="left", on=["run_key", "commit"],
                              validate="one_to_one", indicator=True)
        if not matching["_merge"].eq("both").all():
            raise ValueError(f"Missing recorded {arm} run for {variant}")
        selected.append(matching.drop(columns="_merge"))
    return pd.concat(selected, ignore_index=True)


def pair_ablation_runs(
    runs: pd.DataFrame, config: dict, *, variant: str, stage: str = "final"
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return coverage by dataset and paired quality results for one E3 variant.

    Match successful SAGSC runs at the requested stage. Full may come from E1
    or E3. Every pair shares its seed, data checksum, source commit, solver,
    and unchanged configuration. Report metrics in the original 0–1 scale.
    """
    full_settings = config["variants"]["full"]
    ablation_settings = config["variants"][variant]
    changed = [key for key in VARIANT_COLUMNS if full_settings[key] != ablation_settings[key]]
    if len(changed) != 1:
        raise ValueError(f"{variant} must change exactly one Full setting")

    datasets = config["experiments"]["E3"]["datasets"]
    keys = ["dataset", "seed", "checksum", "commit", "p", "k", "solver", "n_init"]
    if "preprocessing_version" in runs:
        keys.append("preprocessing_version")
    keys.extend(column for key, column in VARIANT_COLUMNS.items() if key != changed[0])
    required = set(keys) | set(QUALITY_METRICS) | set(VARIANT_COLUMNS.values()) | {
        "stage", "status", "method", "experiment", "variant", "run_key", "wandb_id",
    }
    missing = required.difference(runs.columns)
    if missing:
        raise ValueError(f"Missing run columns: {', '.join(sorted(missing))}")

    valid = runs.loc[
        runs["stage"].eq(stage) & runs["status"].eq("succeeded")
        & runs["method"].eq("sagsc") & runs["dataset"].isin(datasets)
        & runs["seed"].isin(config["seeds"])
    ].copy()
    valid["normalize_affinity"] = (
        valid["normalize_affinity"].astype("string").str.lower().map({"true": True, "false": False})
    )
    valid = valid.dropna(subset=keys)
    valid = valid.loc[
        valid["commit"].ne("unknown") & valid["commit"].ne("") & valid["checksum"].ne("")
        & valid["p"].eq(valid["dataset"].map({d: config["datasets"][d]["p"] for d in datasets}))
        & valid["k"].eq(valid["dataset"].map({d: config["datasets"][d]["k"] for d in datasets}))
        & valid["n_init"].eq(config["kmeans"]["n_init"])
        & np.isfinite(valid[list(QUALITY_METRICS)].to_numpy(dtype=float)).all(axis=1)
    ]

    def select(name: str, experiments: tuple[str, ...], settings: dict) -> pd.DataFrame:
        return valid.loc[
            valid["variant"].eq(name) & valid["experiment"].isin(experiments)
            & np.isclose(valid["b"].to_numpy(dtype=float), settings["bias"], rtol=0, atol=1e-15)
            & valid["normalize_affinity"].eq(settings["normalize_affinity"])
            & valid["graph_normalization"].eq(settings["graph_normalization"])
        ]

    full = select("full", ("E1", "E3"), full_settings)
    treatment = select(variant, ("E3",), ablation_settings)
    columns = keys + [*QUALITY_METRICS, "experiment", "run_key", "wandb_id"]
    if "runtime_s" in valid:
        columns.append("runtime_s")
    pairs = full[columns].merge(
        treatment[columns], on=keys, suffixes=("_full", "_ablation"), validate="one_to_one"
    )
    if pairs.duplicated(["dataset", "seed"]).any():
        raise ValueError("Multiple valid ablation pairs for the same dataset and seed")

    for metric in QUALITY_METRICS:
        pairs[f"delta_{metric}"] = pairs[f"{metric}_ablation"] - pairs[f"{metric}_full"]

    coverage = pd.DataFrame({
        "Full seeds": full.groupby("dataset")["seed"].nunique(),
        "Ablation seeds": treatment.groupby("dataset")["seed"].nunique(),
        "Paired seeds": pairs.groupby("dataset")["seed"].nunique(),
    }).reindex(datasets).fillna(0).astype(int)
    return coverage, pairs.sort_values(["dataset", "seed"]).reset_index(drop=True)
