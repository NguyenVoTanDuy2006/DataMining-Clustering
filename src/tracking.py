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

import csv
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
from typing import Any, Mapping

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
    """Ghi một bản ghi thực nghiệm dạng JSON nguyên tử vào ``<out_dir>/<stage>/<run_key>.json``."""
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
    """Đọc các bản ghi JSON đã lưu, có lọc tùy chọn theo ``stage``, ``status``, ``experiment``."""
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
    """Dựng lại tệp CSV tổng hợp từ các JSON nguyên tử (chống trùng khi retry)."""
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


def log_to_wandb(
    record: Mapping[str, Any],
    *,
    project: str = "hcmus-dm-sagsc",
    mode: str = "offline",
) -> tuple[str | None, str | None]:
    """Đồng bộ bản ghi sang W&B sau khi đã lưu cục bộ.

    Trả về ``(wandb_run_id, wandb_error)``. Lỗi W&B được bắt trọn để không ảnh
    hưởng trạng thái thực nghiệm đã lưu trên đĩa.
    """
    if mode == "disabled":
        return None, None
    try:
        import wandb

        run = wandb.init(
            project=project,
            name=str(record["run_key"]),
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
