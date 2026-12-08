"""Run the released SAGSC code and pair its quality scores with group E1 runs."""

import argparse
import csv
import hashlib
import importlib
from importlib.metadata import version
import json
import math
import os
from pathlib import Path
import platform
import subprocess
import sys
from time import perf_counter

import numpy as np
import tensorflow as tf
from threadpoolctl import threadpool_info, threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
UPSTREAM_SHA = "97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8"
METRICS = ("acc", "nmi", "ari")


def upstream_module(checkout):
    """Import the pinned upstream implementation from its own checkout."""
    commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=checkout, text=True
    ).strip()
    if commit != UPSTREAM_SHA:
        raise ValueError(f"Expected upstream commit {UPSTREAM_SHA}, got {commit}")
    subprocess.run(
        ["git", "diff", "--exit-code", "HEAD", "--", "utils.py", "run.py"],
        cwd=checkout,
        check=True,
    )
    os.chdir(checkout)
    sys.path.insert(0, str(checkout))
    return importlib.import_module("utils")


def compare_dataset(author, dataset, entry, settings, full, seeds, group_runs):
    """Keep the released preprocessing and model defaults for every seed."""
    with Path("data", f"{dataset}.mat").open("rb") as source:
        checksum = hashlib.file_digest(source, "sha256").hexdigest()
    if checksum != entry["file_sha256"]:
        raise ValueError(f"{dataset}: checksum differs from the E1 manifest")
    adjacency, features, truth, k = author.datagen(dataset)
    if k != settings["k"] or features.shape != (entry["n_nodes"], entry["n_features"]):
        raise ValueError(f"{dataset}: input does not match the group configuration")
    p, bias = settings["p"], 2**-0.5
    if not math.isclose(bias, full["bias"]):
        raise ValueError("The upstream and group kernel biases differ")
    normalized, features = author.preprocess_dataset(
        adjacency, features, tf_idf=True, sparse=True
    )
    adjacency = author.convert_sparse_matrix_to_sparse_tensor(normalized.astype("float64"))
    features = tf.convert_to_tensor(features.toarray().astype("float64"))

    for seed in seeds:
        (group,) = [
            row for row in group_runs
            if (row["dataset"], int(row["seed"])) == (dataset, seed)
        ]
        if (group["checksum"], int(group["p"]), int(group["k"])) != (checksum, p, k):
            raise ValueError(f"{dataset} seed {seed}: group inputs do not match")
        if (
            not math.isclose(float(group["b"]), bias)
            or group["normalize_affinity"].lower() != "true"
            or group["graph_normalization"] != full["graph_normalization"]
        ):
            raise ValueError(f"{dataset} seed {seed}: group Full configuration does not match")

        tf.keras.utils.set_random_seed(seed)
        start = perf_counter()
        propagated = author.convolve(features, adjacency, p)
        labels, embedding = author.run_model(propagated, c=bias, k=k)
        runtime = perf_counter() - start
        quality = {
            "acc": author.clustering_accuracy(truth, labels),
            "nmi": author.nmi(truth, labels),
            "ari": author.ari(truth, labels),
        }
        if (
            labels.shape != truth.shape
            or len(np.unique(labels)) != k
            or embedding.shape != (len(truth), k)
            or not np.isfinite(embedding).all()
            or not all(math.isfinite(value) for value in quality.values())
        ):
            raise ValueError(f"{dataset} seed {seed}: invalid upstream result")
        print(f"{dataset} seed {seed}: {quality['acc']:.4f} ACC", flush=True)
        yield {
            "stage": "author_code",
            "source_id": f"author_{UPSTREAM_SHA[:7]}_{dataset}_s{seed}",
            "dataset": dataset, "seed": seed, "checksum": checksum, "p": p, "k": k,
            "b": bias, "author_commit": UPSTREAM_SHA, "author_runtime_s": runtime,
            "group_commit": group["commit"], "group_run_key": group["run_key"],
            **{f"author_{metric}": quality[metric] for metric in METRICS},
            **{f"group_{metric}": float(group[metric]) for metric in METRICS},
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    config = json.loads((ROOT / "configs/experiments.json").read_text())
    manifest = json.loads((ROOT / "configs/datasets_manifest.json").read_text())
    with (ROOT / "results/tables/runs_summary.csv").open(newline="") as source:
        group_runs = [
            row for row in csv.DictReader(source)
            if (row["experiment"], row["stage"], row["method"], row["variant"], row["status"])
            == ("E1", "final", "sagsc", "full", "succeeded")
        ]

    author = upstream_module(args.checkout.resolve())
    with threadpool_limits(limits=1):
        rows = [
            row for dataset in config["experiments"]["E1"]["datasets"]
            for row in compare_dataset(
                author, dataset, manifest["datasets"][dataset], config["datasets"][dataset],
                config["variants"]["full"], config["seeds"], group_runs,
            )
        ]
        threadpools = [
            {key: pool[key] for key in ("internal_api", "version", "num_threads")}
            for pool in threadpool_info()
        ]

    output.mkdir(parents=True, exist_ok=True)
    with (output / "comparison.csv").open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    environment = {
        "author_commit": UPSTREAM_SHA,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "tensorflow": tf.__version__,
        "tensorflow_devices": [device.device_type for device in tf.config.list_physical_devices()],
        "threadpools": threadpools,
        "numpy": np.__version__,
        "scipy": version("scipy"),
        "scikit_learn": version("scikit-learn"),
        "author_kmeans_defaults": author.KMeans().get_params(),
        "author_truncated_svd_defaults": author.TruncatedSVD().get_params(),
    }
    (output / "environment.json").write_text(json.dumps(environment, indent=2) + "\n")


if __name__ == "__main__":
    main()
