"""Tải, xác minh checksum và chuẩn bị 4 bộ dữ liệu đồ thị (ACM, DBLP, Wiki, Cora).

Quy ước tiền xử lý (preprocessing v1.0, đồng nhất với DL-01 trong method_spec.md):
- ACM, DBLP, Wiki: đọc ``W``, ``fea``, ``gnd`` từ archive dữ liệu SAGSC (đã ghim
  commit và kiểm tra SHA-256); giữ nguyên trọng số cạnh và self-loop sẵn có từ
  nguồn, gọi ``sum_duplicates()`` và ``eliminate_zeros()``, kiểm tra đối xứng,
  không âm và hữu hạn.
- Cora: đọc ``cora.content`` và ``cora.cites`` (mirror LINQS/pygcn đã ghim
  commit và kiểm tra SHA-256); lấy hợp vô hướng không trọng số của các cạnh
  trích dẫn (loại self-loop nếu có), giữ thứ tự node theo ``cora.content``.
- Mọi bộ dữ liệu trả về :class:`DatasetBundle` với ``adjacency`` kiểu
  ``scipy.sparse.csr_array`` ``float64`` đối xứng, ``features`` dense
  ``np.ndarray`` ``float64`` hữu hạn và ``labels`` nguyên 1-D liên tục ``0..k-1``.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
from typing import Any
from urllib.request import Request, urlopen
import zipfile

import numpy as np
from scipy import io as sio
from scipy import sparse

PREPROCESSING_VERSION = "1.0"
SUPPORTED_DATASETS = ("acm", "dblp", "wiki", "cora")

SAGSC_ARCHIVE_URL = (
    "https://raw.githubusercontent.com/chakib401/SAGSC/"
    "97a6e01f66086f1bae5f0dce107ee3c48a0d6fe8/data.zip"
)
SAGSC_ARCHIVE_SHA256 = (
    "8b533ed84eb33c3fca417404c1e0279eedbb4f616a0bb3593c4684a9556ff7af"
)

CORA_CONTENT_URL = (
    "https://raw.githubusercontent.com/tkipf/pygcn/"
    "1600b5b748b3976413d1e307540ccc62605b4d6d/data/cora/cora.content"
)
CORA_CONTENT_SHA256 = (
    "b8ebed0fd45e53995abafd1b70cf6a9fcc8f86abc5826d69b97fe6ca46e9c8ee"
)

CORA_CITES_URL = (
    "https://raw.githubusercontent.com/tkipf/pygcn/"
    "1600b5b748b3976413d1e307540ccc62605b4d6d/data/cora/cora.cites"
)
CORA_CITES_SHA256 = (
    "ec1a372391b7f0f60a6aff0084e8abd8f19f0faa7e1f2441a41c492042d5945e"
)


@dataclass(frozen=True)
class DatasetBundle:
    """Gói dữ liệu đồ thị có thuộc tính đã chuẩn hóa và kèm provenance."""

    name: str
    adjacency: sparse.csr_array
    features: np.ndarray
    labels: np.ndarray
    n_clusters: int
    checksum: str
    metadata: dict[str, Any]


def sha256_file(path: str | Path) -> str:
    """Tính mã băm SHA-256 dạng hex của một tệp trên đĩa."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _download_with_checksum(url: str, destination: Path, expected_sha256: str) -> str:
    """Tải tệp nếu chưa tồn tại và xác minh SHA-256."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        actual = sha256_file(destination)
        if actual == expected_sha256:
            return actual
        raise ValueError(
            f"Checksum mismatch for existing file {destination}: "
            f"expected {expected_sha256}, got {actual}"
        )

    tmp_path = destination.with_suffix(destination.suffix + ".part")
    request = Request(url, headers={"User-Agent": "DataMining-Clustering/0.1"})
    try:
        with urlopen(request, timeout=60) as response, tmp_path.open("wb") as out:
            while True:
                chunk = response.read(1 << 20)
                if not chunk:
                    break
                out.write(chunk)
        actual = sha256_file(tmp_path)
        if actual != expected_sha256:
            tmp_path.unlink(missing_ok=True)
            raise ValueError(
                f"Downloaded file from {url} failed SHA-256 check: "
                f"expected {expected_sha256}, got {actual}"
            )
        tmp_path.replace(destination)
        return actual
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise


def _ensure_sagsc_mat(name: str, root: Path, *, download: bool) -> tuple[Path, str]:
    """Đảm bảo tệp .mat của ACM/DBLP/Wiki đã sẵn sàng và trả về (path, sha256)."""
    zip_path = root / "sagsc" / "data.zip"
    if not zip_path.exists():
        if not download:
            raise FileNotFoundError(
                f"Missing {zip_path}. Pass download=True to fetch from {SAGSC_ARCHIVE_URL}."
            )
        _download_with_checksum(SAGSC_ARCHIVE_URL, zip_path, SAGSC_ARCHIVE_SHA256)
    else:
        actual = sha256_file(zip_path)
        if actual != SAGSC_ARCHIVE_SHA256:
            raise ValueError(
                f"Checksum mismatch for {zip_path}: "
                f"expected {SAGSC_ARCHIVE_SHA256}, got {actual}"
            )

    extract_dir = root / "sagsc" / "extracted"
    mat_path = _find_mat_file(extract_dir, name)
    if mat_path is None:
        extract_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path, "r") as archive:
            archive.extractall(extract_dir)
        mat_path = _find_mat_file(extract_dir, name)
    if mat_path is None:
        raise FileNotFoundError(
            f"Could not find {name}.mat inside extracted archive at {extract_dir}"
        )
    return mat_path, sha256_file(mat_path)


def _find_mat_file(directory: Path, name: str) -> Path | None:
    """Tìm tệp `<name>.mat` không phân biệt hoa thường trong thư mục."""
    if not directory.exists():
        return None
    target = f"{name.lower()}.mat"
    for candidate in sorted(directory.rglob("*.mat")):
        if candidate.name.lower() == target:
            return candidate
    return None


def _ensure_cora_files(root: Path, *, download: bool) -> tuple[Path, Path, str]:
    """Đảm bảo `cora.content` và `cora.cites` sẵn sàng và trả về checksum tổng hợp."""
    cora_dir = root / "cora"
    content_path = cora_dir / "cora.content"
    cites_path = cora_dir / "cora.cites"

    for path, url, expected in (
        (content_path, CORA_CONTENT_URL, CORA_CONTENT_SHA256),
        (cites_path, CORA_CITES_URL, CORA_CITES_SHA256),
    ):
        if not path.exists():
            if not download:
                raise FileNotFoundError(
                    f"Missing {path}. Pass download=True to fetch from {url}."
                )
            _download_with_checksum(url, path, expected)
        else:
            actual = sha256_file(path)
            if actual != expected:
                raise ValueError(
                    f"Checksum mismatch for {path}: expected {expected}, got {actual}"
                )

    combined = hashlib.sha256(
        f"cora.content:{CORA_CONTENT_SHA256}\ncora.cites:{CORA_CITES_SHA256}\n".encode()
    ).hexdigest()
    return content_path, cites_path, combined


def _validate_and_summarize(
    name: str,
    adjacency: sparse.csr_array,
    features: np.ndarray,
    labels: np.ndarray,
    *,
    checksum: str,
    source_meta: dict[str, Any],
) -> DatasetBundle:
    """Kiểm tra tính hợp lệ của dữ liệu và đóng gói thành :class:`DatasetBundle`."""
    adj = sparse.csr_array(adjacency, dtype=np.float64, copy=True)
    adj.sum_duplicates()
    adj.eliminate_zeros()

    n_nodes = adj.shape[0]
    if adj.ndim != 2 or adj.shape[0] != adj.shape[1] or n_nodes == 0:
        raise ValueError(f"Invalid adjacency shape for {name}: {adj.shape}")
    if not np.isfinite(adj.data).all():
        raise ValueError(f"Adjacency for {name} contains non-finite values")
    if (adj.data < 0).any():
        raise ValueError(f"Adjacency for {name} contains negative weights")
    if (adj != adj.T).nnz:
        raise ValueError(f"Adjacency for {name} is not symmetric")

    feat = np.asarray(features, dtype=np.float64)
    if feat.ndim != 2 or feat.shape[0] != n_nodes or feat.shape[1] == 0:
        raise ValueError(f"Invalid features shape for {name}: {feat.shape}")
    if not np.isfinite(feat).all():
        raise ValueError(f"Features for {name} contain non-finite values")

    lbl = np.asarray(labels).ravel()
    if lbl.shape[0] != n_nodes:
        raise ValueError(
            f"Label count {lbl.shape[0]} does not match n_nodes={n_nodes} for {name}"
        )
    _, inverse, counts = np.unique(lbl, return_inverse=True, return_counts=True)
    normalized_labels = inverse.astype(np.int64)
    n_clusters = int(counts.size)
    imbalance = float(counts.max() / counts.min())

    upper_tri_with_diag = int(sparse.triu(adj, k=0).nnz)
    upper_tri_no_diag = int(sparse.triu(adj, k=1).nnz)
    n_self_loops = int(np.count_nonzero(adj.diagonal()))
    max_weight = float(adj.data.max()) if adj.nnz > 0 else 0.0

    metadata: dict[str, Any] = {
        "preprocessing_version": PREPROCESSING_VERSION,
        "n_nodes": int(n_nodes),
        "n_features": int(feat.shape[1]),
        "n_clusters": n_clusters,
        "n_edges_upper_tri_with_diag": upper_tri_with_diag,
        "n_edges_undirected_no_diag": upper_tri_no_diag,
        "n_self_loops_in_source": n_self_loops,
        "max_edge_weight": max_weight,
        "class_imbalance": round(imbalance, 4),
        "class_counts": [int(c) for c in counts],
        **source_meta,
    }
    return DatasetBundle(
        name=name,
        adjacency=adj,
        features=feat,
        labels=normalized_labels,
        n_clusters=n_clusters,
        checksum=checksum,
        metadata=metadata,
    )


def _load_sagsc_mat_dataset(name: str, root: Path, *, download: bool) -> DatasetBundle:
    """Đọc ACM, DBLP hoặc Wiki từ tệp ``.mat`` của archive SAGSC."""
    mat_path, mat_sha = _ensure_sagsc_mat(name, root, download=download)
    raw = sio.loadmat(mat_path)

    adj_raw = raw["W"]
    fea_raw = raw["fea"]
    gnd_raw = raw["gnd"]

    adj = sparse.csr_array(adj_raw, dtype=np.float64)
    if sparse.issparse(fea_raw):
        features = fea_raw.toarray().astype(np.float64, copy=False)
    else:
        features = np.asarray(fea_raw, dtype=np.float64)
    labels = np.asarray(gnd_raw).ravel()

    return _validate_and_summarize(
        name=name,
        adjacency=adj,
        features=features,
        labels=labels,
        checksum=mat_sha,
        source_meta={
            "source_url": SAGSC_ARCHIVE_URL,
            "archive_sha256": SAGSC_ARCHIVE_SHA256,
            "file_sha256": mat_sha,
            "edge_convention": "preserve_source_weights_and_self_loops",
        },
    )


def _load_cora_dataset(root: Path, *, download: bool) -> DatasetBundle:
    """Đọc Cora từ ``cora.content`` và ``cora.cites`` (mirror LINQS/pygcn)."""
    content_path, cites_path, combined_sha = _ensure_cora_files(
        root, download=download
    )

    paper_ids: list[str] = []
    feature_rows: list[list[float]] = []
    raw_labels: list[str] = []
    with content_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            parts = line.strip().split()
            if not parts:
                continue
            paper_ids.append(parts[0])
            feature_rows.append([float(v) for v in parts[1:-1]])
            raw_labels.append(parts[-1])

    id_to_index = {pid: idx for idx, pid in enumerate(paper_ids)}
    n_nodes = len(paper_ids)
    features = np.asarray(feature_rows, dtype=np.float64)

    rows: list[int] = []
    cols: list[int] = []
    with cites_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            parts = line.strip().split()
            if len(parts) < 2:
                continue
            src = id_to_index.get(parts[0])
            dst = id_to_index.get(parts[1])
            if src is None or dst is None or src == dst:
                continue
            rows.extend((src, dst))
            cols.extend((dst, src))

    data = np.ones(len(rows), dtype=np.float64)
    adj = sparse.csr_array((data, (rows, cols)), shape=(n_nodes, n_nodes))
    adj.sum_duplicates()
    if adj.nnz > 0:
        adj.data[:] = 1.0

    label_names = sorted(set(raw_labels))
    label_to_int = {lbl: idx for idx, lbl in enumerate(label_names)}
    labels = np.asarray([label_to_int[lbl] for lbl in raw_labels], dtype=np.int64)

    return _validate_and_summarize(
        name="cora",
        adjacency=adj,
        features=features,
        labels=labels,
        checksum=combined_sha,
        source_meta={
            "source_urls": {
                "cora.content": CORA_CONTENT_URL,
                "cora.cites": CORA_CITES_URL,
            },
            "file_sha256": {
                "cora.content": CORA_CONTENT_SHA256,
                "cora.cites": CORA_CITES_SHA256,
            },
            "label_names": label_names,
            "edge_convention": "undirected_binary_union_no_self_loops",
        },
    )


def load_dataset(
    name: str,
    *,
    root: str | Path = "data",
    download: bool = True,
) -> DatasetBundle:
    """Tải (nếu cần) và đọc một trong 4 bộ dữ liệu: ``acm``, ``dblp``, ``wiki``, ``cora``.

    Tham số:
        name: Tên bộ dữ liệu (không phân biệt hoa thường).
        root: Thư mục lưu cache dữ liệu cục bộ (mặc định ``"data"``).
        download: Tự động tải từ nguồn công khai đã ghim nếu chưa có cục bộ.

    Trả về:
        :class:`DatasetBundle` đã xác minh SHA-256, đối xứng và hữu hạn.

    Lỗi:
        ValueError: Tên dataset không hỗ trợ hoặc checksum/dữ liệu không hợp lệ.
        FileNotFoundError: Không tìm thấy tệp cục bộ khi ``download=False``.
    """
    if not isinstance(name, str):
        raise ValueError(f"dataset name must be a string, got {name!r}")
    normalized = name.strip().lower()
    if normalized not in SUPPORTED_DATASETS:
        raise ValueError(
            f"Unsupported dataset {name!r}. Expected one of {SUPPORTED_DATASETS}."
        )
    root_path = Path(root)
    if normalized == "cora":
        return _load_cora_dataset(root_path, download=download)
    return _load_sagsc_mat_dataset(normalized, root_path, download=download)


def load_manifest(path: str | Path = "configs/datasets_manifest.json") -> dict[str, Any]:
    """Đọc tệp manifest mô tả nguồn, checksum và thống kê 4 bộ dữ liệu."""
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)
