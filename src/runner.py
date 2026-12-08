"""Runner dùng chung cho các thực nghiệm E1–E4 (gọi loader, thuật toán, timer, metrics, tracking).

Ranh giới đo thời gian theo giao thức ``08-05`` (``docs/research/runtime_protocol.md``):
- Dữ liệu đã được nạp sẵn vào RAM dưới dạng :class:`data.DatasetBundle`.
- ``time.perf_counter()`` chỉ bao quanh đúng lời gọi thuật toán từ dữ liệu trong
  RAM đến mảng nhãn cụm; loại trừ nạp file, tính độ đo và ghi/upload W&B.
- Mỗi cặp ``(dataset, method, variant)`` có thể chạy 1 lượt warm-up (không ghi
  vào stage ``final``) trước khi đo các seed chính thức.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import importlib
import json
from pathlib import Path
import time
from typing import Any, Callable, Iterable, Mapping

import numpy as np

from baselines import DEFAULT_N_INIT, kmeans_features, sgc_kmeans, spectral_graph
from data import DatasetBundle, load_dataset
from metrics import evaluate
from tracking import (
    collect_environment,
    load_runs,
    log_to_wandb,
    make_run_key,
    rebuild_csv_summary,
    save_run,
    utc_now_iso,
)

AVAILABLE_BASE_METHODS = ("kmeans", "sc", "sgc_kmeans")


def load_experiments_config(
    path: str | Path = "configs/experiments.json",
) -> dict[str, Any]:
    """Đọc cấu hình ma trận thực nghiệm từ JSON."""
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _resolve_solver_name(method: str, config: Mapping[str, Any]) -> str:
    if method == "kmeans":
        return "sklearn_kmeans_lloyd"
    if method == "sgc_kmeans":
        return "graph_propagate_plus_sklearn_kmeans_lloyd"
    if method == "sc":
        return "normalized_laplacian_arpack_plus_sklearn_kmeans_lloyd"
    if method == "sagsc":
        return str(config.get("svd", {}).get("subspace_solver", "propack"))
    return "unknown"


def _dispatch_method(
    method: str,
    bundle: DatasetBundle,
    *,
    k: int,
    p: int,
    bias: float,
    graph_normalization: str,
    normalize_affinity: bool,
    seed: int,
    n_init: int,
) -> np.ndarray:
    """Gọi đúng hàm thuật toán theo tên ``method`` và trả về mảng nhãn 1-D."""
    if method == "kmeans":
        return kmeans_features(bundle.features, k=k, seed=seed, n_init=n_init)
    if method == "sgc_kmeans":
        return sgc_kmeans(
            bundle.adjacency,
            bundle.features,
            p=p,
            k=k,
            seed=seed,
            n_init=n_init,
            normalization=graph_normalization,
        )
    if method == "sc":
        return spectral_graph(bundle.adjacency, k=k, seed=seed, n_init=n_init)
    if method == "sagsc":
        try:
            model_mod = importlib.import_module("model")
        except ModuleNotFoundError as exc:
            raise NotImplementedError(
                "SAGSC model (src/model.py) is owned by Khang and not yet integrated on this branch."
            ) from exc
        model_config = {
            "k": k,
            "p": p,
            "bias": bias,
            "graph_normalization": graph_normalization,
            "normalize_affinity": normalize_affinity,
            "seed": seed,
            "n_init": n_init,
        }
        labels, _ = model_mod.fit_predict(bundle.adjacency, bundle.features, model_config)
        return np.asarray(labels, dtype=np.int64)
    raise ValueError(f"Unknown method: {method!r}")


def run_single(
    bundle: DatasetBundle,
    *,
    experiment: str,
    stage: str,
    method: str,
    variant: str,
    seed: int,
    p: int | None,
    k: int,
    bias: float | None,
    graph_normalization: str | None,
    normalize_affinity: bool | None,
    n_init: int,
    config: Mapping[str, Any],
    out_dir: str | Path = "results/raw",
    resume: bool = True,
    wandb_mode: str = "disabled",
    environment: Mapping[str, Any] | None = None,
    method_fn: Callable[..., np.ndarray] | None = None,
) -> dict[str, Any]:
    """Chạy một cấu hình trên bundle đã tải và trả về bản ghi thực nghiệm.

    ``experiment``, ``stage``, ``method`` và ``variant`` định danh lượt chạy.
    ``seed``, ``p``, ``k``, ``bias``, ``graph_normalization``,
    ``normalize_affinity`` và ``n_init`` điều khiển thuật toán. ``config``
    cung cấp thiết lập chung, còn ``environment`` ghi đè snapshot môi trường
    nếu đã thu thập ở cấp grid. ``method_fn`` cho phép truyền hàm phân cụm
    thay cho bộ định tuyến mặc định.

    Lưu JSON vào ``out_dir`` và đồng bộ theo ``wandb_mode``. Nếu ``resume``
    được bật, bản ghi thành công đã lưu có thể được trả về trực tiếp.
    """
    preproc_version = str(bundle.metadata.get("preprocessing_version", "1.0"))
    run_key = make_run_key(
        experiment=experiment,
        stage=stage,
        dataset=bundle.name,
        checksum=bundle.checksum,
        preprocessing_version=preproc_version,
        method=method,
        variant=variant,
        seed=seed,
        p=p,
        k=k,
        b=bias,
        graph_normalization=graph_normalization,
        normalize_affinity=normalize_affinity,
        n_init=n_init,
    )

    existing_path = Path(out_dir) / stage / f"{run_key}.json"
    if resume and existing_path.exists():
        existing = json.loads(existing_path.read_text(encoding="utf-8"))
        if existing.get("status") == "succeeded":
            return existing

    env_info = dict(environment) if environment is not None else collect_environment()
    solver_name = _resolve_solver_name(method, config)

    record: dict[str, Any] = {
        "run_key": run_key,
        "timestamp_utc": utc_now_iso(),
        "experiment": experiment,
        "stage": stage,
        "dataset": bundle.name,
        "checksum": bundle.checksum,
        "preprocessing_version": preproc_version,
        "method": method,
        "variant": variant,
        "seed": int(seed),
        "p": p,
        "k": int(k),
        "b": bias,
        "graph_normalization": graph_normalization,
        "normalize_affinity": normalize_affinity,
        "solver": solver_name,
        "n_init": int(n_init),
        "status": "failed",
        "error_message": None,
        "commit": env_info.get("commit", "unknown"),
        "environment": env_info,
        "acc": None,
        "nmi": None,
        "ari": None,
        "runtime_s": None,
        "wandb_id": None,
        "wandb_error": None,
        "source_id": run_key,
    }

    runner_fn = method_fn if method_fn is not None else _dispatch_method
    try:
        t0 = time.perf_counter()
        labels = runner_fn(
            method,
            bundle,
            k=k,
            p=0 if p is None else p,
            bias=0.0 if bias is None else bias,
            graph_normalization=graph_normalization or "symmetric",
            normalize_affinity=True if normalize_affinity is None else normalize_affinity,
            seed=seed,
            n_init=n_init,
        )
        runtime_s = time.perf_counter() - t0
        scores = evaluate(bundle.labels, labels)
        record["status"] = "succeeded"
        record["acc"] = scores["acc"]
        record["nmi"] = scores["nmi"]
        record["ari"] = scores["ari"]
        record["runtime_s"] = float(runtime_s)
    except Exception as exc:
        record["status"] = "failed"
        record["error_message"] = f"{type(exc).__name__}: {exc}"

    # Lưu cục bộ trước khi đồng bộ W&B
    save_run(record, out_dir=out_dir)

    if wandb_mode != "disabled":
        wandb_id, wandb_err = log_to_wandb(
            record,
            project=config.get("project"),
            entity=config.get("entity"),
            mode=wandb_mode,
        )
        record["wandb_id"] = wandb_id
        record["wandb_error"] = wandb_err
        save_run(record, out_dir=out_dir)

    return record


def run_experiment_grid(
    *,
    experiment: str,
    datasets: Iterable[str] | None = None,
    methods: Iterable[str] | None = None,
    variants: Iterable[str] | None = None,
    seeds: Iterable[int] | None = None,
    stage: str = "final",
    config_path: str | Path = "configs/experiments.json",
    data_root: str | Path = "data",
    out_dir: str | Path = "results/raw",
    warmup: bool = True,
    resume: bool = True,
    wandb_mode: str = "disabled",
    rebuild_csv_path: str | Path | None = "results/tables/runs_summary.csv",
) -> list[dict[str, Any]]:
    """Chạy tuần tự một lưới và trả về bản ghi theo thứ tự đã chạy.

    ``experiment`` chọn lưới từ ``config_path``. ``datasets``, ``methods``,
    ``variants`` và ``seeds`` ghi đè phạm vi mặc định. Tải dữ liệu vào
    ``data_root`` và lưu JSON theo ``stage`` trong ``out_dir``. ``warmup``
    bật lượt chạy trước khi đo, ``resume`` cho phép tái dùng lượt đã lưu và
    ``wandb_mode`` chọn cách đồng bộ.

    Với stage final, ``rebuild_csv_path`` chỉ định CSV dựng lại từ JSON
    trong ``out_dir``. Truyền ``None`` để giữ nguyên các bảng hiện có.
    """
    cfg = load_experiments_config(config_path)
    exp_cfg = cfg["experiments"][experiment]
    if "reuse_from" in exp_cfg:
        raise ValueError(
            f"Experiment {experiment} reuses runs from {exp_cfg['reuse_from']} and adds no new final runs."
        )

    ds_list = list(datasets) if datasets is not None else list(exp_cfg["datasets"])
    method_list = list(methods) if methods is not None else list(exp_cfg["methods"])
    variant_list = list(variants) if variants is not None else list(exp_cfg["variants"])
    seed_list = [int(s) for s in (seeds if seeds is not None else cfg["seeds"])]
    n_init = int(cfg["kmeans"]["n_init"])
    env_info = collect_environment()

    results: list[dict[str, Any]] = []
    for ds_name in ds_list:
        bundle = load_dataset(ds_name, root=data_root, download=True)
        ds_cfg = cfg["datasets"][bundle.name]
        k = int(ds_cfg["k"])
        p_default = int(ds_cfg["p"])

        for method in method_list:
            for variant in variant_list:
                var_cfg = cfg["variants"][variant]
                p = None if method in ("kmeans", "sc") else p_default
                bias = float(var_cfg["bias"]) if method == "sagsc" else None
                graph_norm = (
                    str(var_cfg["graph_normalization"])
                    if method in ("sgc_kmeans", "sagsc")
                    else None
                )
                norm_aff = bool(var_cfg["normalize_affinity"]) if method == "sagsc" else None

                if warmup and seed_list:
                    try:
                        _dispatch_method(
                            method,
                            bundle,
                            k=k,
                            p=0 if p is None else p,
                            bias=0.0 if bias is None else bias,
                            graph_normalization=graph_norm or "symmetric",
                            normalize_affinity=True if norm_aff is None else norm_aff,
                            seed=seed_list[0],
                            n_init=1,
                        )
                    except Exception:
                        pass

                for seed in seed_list:
                    rec = run_single(
                        bundle,
                        experiment=experiment,
                        stage=stage,
                        method=method,
                        variant=variant,
                        seed=seed,
                        p=p,
                        k=k,
                        bias=bias,
                        graph_normalization=graph_norm,
                        normalize_affinity=norm_aff,
                        n_init=n_init,
                        config=cfg,
                        out_dir=out_dir,
                        resume=resume,
                        wandb_mode=wandb_mode,
                        environment=env_info,
                    )
                    results.append(rec)

    if rebuild_csv_path is not None and stage == "final":
        rebuild_csv_summary(out_dir=out_dir, csv_path=rebuild_csv_path, stage="final")
    return results


def aggregate_runs(records: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Tổng hợp mean ± std của ACC, NMI, ARI (thang %) và runtime (giây) từ các run thành công."""
    groups: dict[tuple[str, str, str, str], list[Mapping[str, Any]]] = defaultdict(list)
    for rec in records:
        if rec.get("status") != "succeeded":
            continue
        key = (
            str(rec.get("experiment", "")),
            str(rec.get("dataset", "")),
            str(rec.get("method", "")),
            str(rec.get("variant", "")),
        )
        groups[key].append(rec)

    summary: list[dict[str, Any]] = []
    for (exp, ds, method, variant), items in sorted(groups.items()):
        accs = np.asarray([float(r["acc"]) * 100.0 for r in items], dtype=np.float64)
        nmis = np.asarray([float(r["nmi"]) * 100.0 for r in items], dtype=np.float64)
        aris = np.asarray([float(r["ari"]) * 100.0 for r in items], dtype=np.float64)
        rts = np.asarray([float(r["runtime_s"]) for r in items], dtype=np.float64)
        summary.append(
            {
                "experiment": exp,
                "dataset": ds,
                "method": method,
                "variant": variant,
                "n_runs": len(items),
                "acc_mean_pct": float(accs.mean()),
                "acc_std_pct": float(accs.std(ddof=0)),
                "nmi_mean_pct": float(nmis.mean()),
                "nmi_std_pct": float(nmis.std(ddof=0)),
                "ari_mean_pct": float(aris.mean()),
                "ari_std_pct": float(aris.std(ddof=0)),
                "runtime_mean_s": float(rts.mean()),
                "runtime_std_s": float(rts.std(ddof=0)),
            }
        )
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Shared SAGSC experiment runner.")
    parser.add_argument("--experiment", required=True, choices=["E1", "E3", "E4"])
    parser.add_argument("--datasets", nargs="+", default=None)
    parser.add_argument("--methods", nargs="+", default=None)
    parser.add_argument("--variants", nargs="+", default=None)
    parser.add_argument("--seeds", nargs="+", type=int, default=None)
    parser.add_argument("--stage", default="final", choices=["pilot", "final"])
    parser.add_argument(
        "--wandb-mode", default="disabled", choices=["disabled", "offline", "online"]
    )
    parser.add_argument("--no-warmup", action="store_true")
    parser.add_argument("--no-resume", action="store_true")
    parser.add_argument("--out-dir", default="results/raw")
    parser.add_argument("--data-root", default="data")
    args = parser.parse_args(argv)

    records = run_experiment_grid(
        experiment=args.experiment,
        datasets=args.datasets,
        methods=args.methods,
        variants=args.variants,
        seeds=args.seeds,
        stage=args.stage,
        data_root=args.data_root,
        out_dir=args.out_dir,
        warmup=not args.no_warmup,
        resume=not args.no_resume,
        wandb_mode=args.wandb_mode,
    )
    ok = sum(1 for r in records if r["status"] == "succeeded")
    fail = len(records) - ok
    print(f"Completed {len(records)} runs: {ok} succeeded, {fail} failed.")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
