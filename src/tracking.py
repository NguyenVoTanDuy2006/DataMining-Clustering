"""Ghi nhận, kiểm chứng và tổng hợp artifact thực nghiệm (JSON nguyên tử, CSV, W&B).

Thiết kế theo ``docs/research/method_spec.md`` mục 6 và checklist ``08-03``/``08-04``:
- Mỗi lần chạy có ``run_key`` tất định để chống đếm trùng và hỗ trợ resume.
- :func:`save_run` ghi JSON nguyên tử vào ``results/raw/<stage>/<run_key>.json``
  trước khi đồng bộ W&B.
- Lỗi W&B được cô lập vào trường ``wandb_error`` và không làm thay đổi ``status``
  của thuật toán. Mặc định W&B chạy ở chế độ ``offline`` khi chưa đăng nhập để
  có thể ``wandb sync`` sau.
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
from typing import Any, Iterable, Mapping

import numpy as np
import psutil
import scipy
import sklearn
import threadpoolctl

REQUIRED_RECORD_FIELDS = (
    "run_key",
    "timestamp_utc",
    "experiment",
    "stage",
    "dataset",
    "checksum",
    "method",
    "variant",
    "seed",
    "status",
)

CSV_COLUMNS = (
    "run_key",
    "timestamp_utc",
    "experiment",
    "stage",
    "dataset",
    "checksum",
    "method",
    "variant",
    "seed",
    "p",
    "k",
    "b",
    "graph_normalization",
    "normalize_affinity",
    "solver",
    "n_init",
    "status",
    "error_message",
    "acc",
    "nmi",
    "ari",
    "runtime_s",
    "commit",
    "wandb_id",
    "source_id",
)


def utc_now_iso() -> str:
    """Trả về dấu thời gian hiện tại theo chuẩn ISO-8601 UTC."""
    return datetime.now(timezone.utc).isoformat()


def make_run_key(
    *,
    experiment: str,
    stage: str,
    dataset: str,
    checksum: str,
    preprocessing_version: str,
    method: str,
    variant: str,
    seed: int,
    p: int | None = None,
    k: int | None = None,
    b: float | None = None,
    graph_normalization: str | None = None,
    normalize_affinity: bool | None = None,
    n_init: int | None = None,
) -> str:
    """Tạo khóa định danh tất định cho một run (phục vụ dedupe và resume)."""
    payload = {
        "experiment": experiment,
        "stage": stage,
        "dataset": dataset.lower(),
        "checksum": checksum,
        "preprocessing_version": preprocessing_version,
        "method": method,
        "variant": variant,
        "seed": int(seed),
        "p": p,
        "k": k,
        "b": None if b is None else round(float(b), 12),
        "graph_normalization": graph_normalization,
        "normalize_affinity": normalize_affinity,
        "n_init": n_init,
    }
    digest = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()[:12]
    return f"{experiment}_{stage}_{dataset.lower()}_{method}_{variant}_s{int(seed)}_{digest}"


def _git_info() -> dict[str, Any]:
    """Lấy commit hash hiện tại và trạng thái dirty nếu đang trong repo Git."""
    try:
        commit = (
            subprocess.check_output(
                ["git", "rev-parse", "HEAD"], stderr=subprocess.DEVNULL
            )
            .decode("utf-8")
            .strip()
        )
        dirty = bool(
            subprocess.check_output(
                ["git", "status", "--porcelain"], stderr=subprocess.DEVNULL
            )
            .decode("utf-8")
            .strip()
        )
        return {"commit": commit, "git_dirty": dirty}
    except Exception:
        return {"commit": "unknown", "git_dirty": None}


def collect_environment() -> dict[str, Any]:
    """Thu thập thông tin phần cứng, BLAS threads, phiên bản thư viện và Git."""
    git = _git_info()
    tp_info = threadpoolctl.threadpool_info()
    blas_threads = [
        {
            "user_api": item.get("user_api"),
            "internal_api": item.get("internal_api"),
            "num_threads": item.get("num_threads"),
        }
        for item in tp_info
    ]
    mem = psutil.virtual_memory()
    return {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "hardware": {
            "machine": platform.machine(),
            "processor": platform.processor() or platform.machine(),
            "cpu_count_physical": psutil.cpu_count(logical=False),
            "cpu_count_logical": psutil.cpu_count(logical=True),
            "ram_total_gb": round(mem.total / (1024**3), 2),
        },
        "blas_threads": blas_threads,
        "env_thread_vars": {
            var: os.environ.get(var)
            for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")
        },
        "libraries": {
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "scikit_learn": sklearn.__version__,
        },
        **git,
    }


def save_run(record: Mapping[str, Any], *, out_dir: str | Path = "results/raw") -> Path:
    """Ghi nguyên tử ``record`` và trả về đường dẫn JSON đã lưu.

    Bản ghi cần đủ trường provenance, gồm ``stage`` và ``run_key`` để xác
    định đường dẫn ``<out_dir>/<stage>/<run_key>.json``.
    """
    missing = [field for field in REQUIRED_RECORD_FIELDS if field not in record]
    if missing:
        raise ValueError(f"Record is missing required fields: {missing}")

    stage = str(record["stage"])
    run_key = str(record["run_key"])
    target_dir = Path(out_dir) / stage
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / f"{run_key}.json"
    tmp_path = target_dir / f".{run_key}.json.tmp"

    serialized = json.dumps(dict(record), indent=2, sort_keys=True, ensure_ascii=False)
    tmp_path.write_text(serialized + "\n", encoding="utf-8")
    os.replace(tmp_path, target_path)
    return target_path


def load_runs(
    out_dir: str | Path = "results/raw",
    *,
    stage: str | None = None,
    status: str | None = None,
    experiment: str | None = None,
) -> list[dict[str, Any]]:
    """Trả về danh sách bản ghi JSON dưới ``out_dir``, theo thứ tự đường dẫn.

    Có thể giới hạn theo ``stage``, ``status`` và ``experiment``. Trả về
    danh sách rỗng nếu thư mục được chọn chưa có bản ghi.
    """
    base = Path(out_dir)
    if not base.exists():
        return []

    search_root = base / stage if stage is not None else base
    if not search_root.exists():
        return []

    records: list[dict[str, Any]] = []
    for path in sorted(search_root.rglob("*.json")):
        if path.name.startswith("."):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if status is not None and data.get("status") != status:
            continue
        if experiment is not None and data.get("experiment") != experiment:
            continue
        records.append(data)
    return records


def rebuild_csv_summary(
    out_dir: str | Path = "results/raw",
    csv_path: str | Path = "results/tables/runs_summary.csv",
    *,
    stage: str | None = "final",
) -> Path:
    """Dựng lại CSV từ JSON thuộc ``stage`` dưới ``out_dir``.

    Thay thế nội dung ``csv_path`` bằng kết quả tổng hợp và trả về đường dẫn
    đã ghi. Để xuất riêng một đợt, truyền đường dẫn CSV riêng cho đợt đó.
    """
    records = load_runs(out_dir, stage=stage)
    target = Path(csv_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(target.suffix + ".tmp")

    with tmp.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(CSV_COLUMNS))
        writer.writeheader()
        for rec in records:
            row = {col: rec.get(col) for col in CSV_COLUMNS}
            writer.writerow(row)
    os.replace(tmp, target)
    return target


DEFAULT_WANDB_ENTITY = "lekhangphuc24127180-hcmus"
DEFAULT_WANDB_PROJECT = "sagsc-clustering-reproduction"


def load_dotenv_if_present(path: str | Path = ".env") -> None:
    """Nạp các biến môi trường từ ``.env`` cục bộ nếu tồn tại (không ghi đè env sẵn có)."""
    env_path = Path(path)
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and not os.environ.get(key):
            os.environ[key] = value


def log_to_wandb(
    record: Mapping[str, Any],
    *,
    project: str | None = None,
    entity: str | None = None,
    mode: str = "offline",
) -> tuple[str | None, str | None]:
    """Đồng bộ bản ghi sang W&B sau khi đã lưu cục bộ.

    Trả về ``(wandb_run_id, wandb_error)``. Lỗi W&B được bắt trọn để không ảnh
    hưởng trạng thái thực nghiệm đã lưu trên đĩa.
    """
    if mode == "disabled":
        return None, None
    load_dotenv_if_present()
    resolved_project = project or os.environ.get("WANDB_PROJECT") or DEFAULT_WANDB_PROJECT
    resolved_entity = entity or os.environ.get("WANDB_ENTITY") or DEFAULT_WANDB_ENTITY
    try:
        import wandb

        run = wandb.init(
            entity=resolved_entity,
            project=resolved_project,
            name=str(record["run_key"]),
            group=f"{record.get('experiment')}_{record.get('dataset')}",
            job_type=str(record.get("stage", "final")),
            tags=[
                str(record.get("experiment", "")),
                str(record.get("dataset", "")),
                str(record.get("method", "")),
                str(record.get("variant", "")),
                str(record.get("stage", "")),
            ],
            mode=mode,
            config={
                key: record.get(key)
                for key in (
                    "experiment",
                    "stage",
                    "dataset",
                    "checksum",
                    "method",
                    "variant",
                    "seed",
                    "p",
                    "k",
                    "b",
                    "graph_normalization",
                    "normalize_affinity",
                    "solver",
                    "n_init",
                    "commit",
                )
            },
            reinit="finish_previous",
        )
        metrics_payload = {
            key: record[key]
            for key in ("acc", "nmi", "ari", "runtime_s")
            if record.get(key) is not None
        }
        if metrics_payload:
            run.log(metrics_payload)
        run_id = str(run.id)
        run.finish()
        return run_id, None
    except Exception as exc:
        return None, str(exc)


def load_runs_from_csv(
    csv_path: str | Path = "results/tables/runs_summary.csv",
    *,
    stage: str | None = None,
    status: str | None = None,
) -> list[dict[str, Any]]:
    """Đọc các bản ghi từ CSV tổng hợp (phục vụ audit khi chưa có ``results/raw/``)."""
    path = Path(csv_path)
    if not path.exists():
        return []
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if stage is not None and row.get("stage") != stage:
                continue
            if status is not None and row.get("status") != status:
                continue
            normalized = {k: (None if v == "" else v) for k, v in row.items()}
            if normalized.get("seed") is not None:
                normalized["seed"] = int(normalized["seed"])
            records.append(normalized)
    return records


def expected_run_specs(
    config_path: str | Path = "configs/experiments.json",
    *,
    include_e3_full: bool = False,
) -> list[tuple[str, str, str, str, int]]:
    """Sinh danh sách đầy đủ các tổ hợp ``(experiment, dataset, method, variant, seed)`` dự kiến.

    Mặc định ``include_e3_full=False`` cho đúng **220** run (E1: 120, E3 mới: 60, E4: 40);
    đặt ``True`` nếu chạy riêng 20 run Full đối chứng cho E3 (tổng **240** run).
    """
    cfg = json.loads(Path(config_path).read_text(encoding="utf-8"))
    seeds = [int(s) for s in cfg["seeds"]]
    specs: list[tuple[str, str, str, str, int]] = []
    for exp_name, exp_cfg in cfg["experiments"].items():
        if "reuse_from" in exp_cfg:
            continue
        variants = list(exp_cfg["variants"])
        if exp_name == "E3" and not include_e3_full:
            variants = [v for v in variants if v != "full"]
        for ds in exp_cfg["datasets"]:
            for method in exp_cfg["methods"]:
                for variant in variants:
                    for seed in seeds:
                        specs.append((exp_name, ds.lower(), method, variant, seed))
    return specs


def audit_runs(
    records: Iterable[Mapping[str, Any]],
    *,
    config_path: str | Path = "configs/experiments.json",
    manifest_path: str | Path = "configs/datasets_manifest.json",
    include_e3_full: bool = False,
) -> dict[str, Any]:
    """Kiểm toán tổ hợp run final: phát hiện thiếu, trùng, lỗi, thiếu W&B ID và sai checksum."""
    expected = expected_run_specs(config_path, include_e3_full=include_e3_full)
    expected_set = set(expected)

    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))["datasets"]
    expected_checksums = {
        ds: entry.get("file_sha256") if isinstance(entry.get("file_sha256"), str) else entry.get("combined_sha256")
        for ds, entry in manifest.items()
    }

    succeeded_counts: Counter[tuple[str, str, str, str, int]] = Counter()
    failed_runs: list[dict[str, Any]] = []
    missing_wandb_ids: list[str] = []
    checksum_mismatches: list[dict[str, Any]] = []

    for rec in records:
        if rec.get("stage") != "final":
            continue
        ds = str(rec.get("dataset", "")).lower()
        combo = (
            str(rec.get("experiment", "")),
            ds,
            str(rec.get("method", "")),
            str(rec.get("variant", "")),
            int(rec["seed"]),
        )
        expected_sha = expected_checksums.get(ds)
        if expected_sha and rec.get("checksum") != expected_sha:
            checksum_mismatches.append(
                {
                    "run_key": rec.get("run_key"),
                    "dataset": ds,
                    "expected": expected_sha,
                    "actual": rec.get("checksum"),
                }
            )
        if rec.get("status") == "succeeded":
            succeeded_counts[combo] += 1
            if not rec.get("wandb_id"):
                missing_wandb_ids.append(str(rec.get("run_key")))
        else:
            failed_runs.append(
                {
                    "run_key": rec.get("run_key"),
                    "combo": combo,
                    "status": rec.get("status"),
                    "error_message": rec.get("error_message"),
                }
            )

    missing = [combo for combo in expected if succeeded_counts[combo] == 0]
    duplicates = [combo for combo, count in sorted(succeeded_counts.items()) if count > 1]
    succeeded_expected = sum(1 for combo in expected_set if succeeded_counts[combo] >= 1)

    return {
        "expected_count": len(expected),
        "succeeded_expected_count": succeeded_expected,
        "missing_count": len(missing),
        "duplicate_count": len(duplicates),
        "failed_count": len(failed_runs),
        "missing_wandb_count": len(missing_wandb_ids),
        "checksum_mismatch_count": len(checksum_mismatches),
        "missing_combinations": missing,
        "duplicate_combinations": duplicates,
        "failed_runs": failed_runs,
        "missing_wandb_ids": missing_wandb_ids,
        "checksum_mismatches": checksum_mismatches,
        "passed": (
            len(missing) == 0
            and len(duplicates) == 0
            and len(failed_runs) == 0
            and len(missing_wandb_ids) == 0
            and len(checksum_mismatches) == 0
        ),
    }


def sync_raw_runs_to_wandb(
    *,
    raw_dir: str | Path = "results/raw",
    csv_path: str | Path = "results/tables/runs_summary.csv",
    stage: str = "final",
    project: str | None = None,
    entity: str | None = None,
    mode: str = "online",
) -> tuple[int, int]:
    """Đồng bộ các run đã lưu cục bộ nhưng chưa có ``wandb_id`` lên W&B và dựng lại CSV."""
    runs = load_runs(raw_dir, stage=stage, status="succeeded")
    synced = 0
    failed = 0
    for rec in runs:
        if rec.get("wandb_id"):
            continue
        run_id, err = log_to_wandb(rec, project=project, entity=entity, mode=mode)
        rec["wandb_id"] = run_id
        rec["wandb_error"] = err
        save_run(rec, out_dir=raw_dir)
        if run_id:
            synced += 1
        else:
            failed += 1
    if stage == "final":
        rebuild_csv_summary(out_dir=raw_dir, csv_path=csv_path, stage="final")
    return synced, failed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit and sync SAGSC experiment artifacts.")
    parser.add_argument("--audit", action="store_true", help="Run completeness & integrity audit.")
    parser.add_argument("--sync-raw", action="store_true", help="Sync local raw runs missing wandb_id to W&B.")
    parser.add_argument("--source", choices=["raw", "csv"], default="csv")
    parser.add_argument("--raw-dir", default="results/raw")
    parser.add_argument("--csv-path", default="results/tables/runs_summary.csv")
    parser.add_argument("--wandb-mode", choices=["online", "offline"], default="online")
    parser.add_argument("--include-e3-full", action="store_true")
    args = parser.parse_args(argv)

    if args.sync_raw:
        synced, failed = sync_raw_runs_to_wandb(
            raw_dir=args.raw_dir,
            csv_path=args.csv_path,
            stage="final",
            mode=args.wandb_mode,
        )
        print(f"Synced {synced} runs to W&B ({failed} failed).")
        return 0 if failed == 0 else 1

    if not args.audit:
        parser.print_help()
        return 0

    records = (
        load_runs(args.raw_dir, stage="final")
        if args.source == "raw"
        else load_runs_from_csv(args.csv_path, stage="final")
    )
    report = audit_runs(records, include_e3_full=args.include_e3_full)
    summary = {
        k: report[k]
        for k in (
            "expected_count",
            "succeeded_expected_count",
            "missing_count",
            "duplicate_count",
            "failed_count",
            "missing_wandb_count",
            "checksum_mismatch_count",
            "passed",
        )
    }
    print(json.dumps(summary, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
