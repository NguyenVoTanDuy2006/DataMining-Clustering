"""Kiểm thử cho module tải và chuẩn bị dữ liệu (src/data.py)."""

from __future__ import annotations

from pathlib import Path
import zipfile

import numpy as np
import pytest
from scipy import io as sio
from scipy import sparse

import data as data_module
from data import (
    PREPROCESSING_VERSION,
    SUPPORTED_DATASETS,
    DatasetBundle,
    _validate_and_summarize,
    load_dataset,
    load_manifest,
    sha256_file,
)


def test_supported_datasets_and_manifest_schema():
    manifest = load_manifest("configs/datasets_manifest.json")
    assert manifest["preprocessing_version"] == PREPROCESSING_VERSION
    for name in SUPPORTED_DATASETS:
        entry = manifest["datasets"][name]
        assert entry["n_nodes"] > 0
        assert entry["n_features"] > 0
        assert entry["n_clusters"] >= 2
        assert "edge_convention" in entry


@pytest.mark.parametrize("bad_name", ["unknown", "", 123, None])
def test_invalid_dataset_name_raises(bad_name):
    with pytest.raises(ValueError):
        load_dataset(bad_name, download=False)


def test_missing_local_files_without_download_raises(tmp_path):
    for name in ("acm", "cora"):
        with pytest.raises(FileNotFoundError):
            load_dataset(name, root=tmp_path, download=False)


def test_validate_and_summarize_rejects_bad_inputs():
    good_adj = sparse.csr_array([[0.0, 1.0], [1.0, 0.0]])
    good_feat = np.array([[1.0, 2.0], [3.0, 4.0]])
    good_lbl = np.array([10, 20])

    bundle = _validate_and_summarize(
        "toy", good_adj, good_feat, good_lbl, checksum="abc", source_meta={}
    )
    assert isinstance(bundle, DatasetBundle)
    assert bundle.n_clusters == 2
    assert bundle.labels.tolist() == [0, 1]
    assert bundle.adjacency.dtype == np.float64
    assert bundle.features.dtype == np.float64

    asym = sparse.csr_array([[0.0, 1.0], [0.0, 0.0]])
    with pytest.raises(ValueError, match="symmetric"):
        _validate_and_summarize("toy", asym, good_feat, good_lbl, checksum="a", source_meta={})

    neg = sparse.csr_array([[0.0, -1.0], [-1.0, 0.0]])
    with pytest.raises(ValueError, match="negative"):
        _validate_and_summarize("toy", neg, good_feat, good_lbl, checksum="a", source_meta={})

    nan_feat = np.array([[np.nan, 1.0], [2.0, 3.0]])
    with pytest.raises(ValueError, match="non-finite"):
        _validate_and_summarize("toy", good_adj, nan_feat, good_lbl, checksum="a", source_meta={})


def test_cora_loader_parses_undirected_union_and_verifies_checksum(tmp_path, monkeypatch):
    cora_dir = tmp_path / "cora"
    cora_dir.mkdir()
    content_path = cora_dir / "cora.content"
    cites_path = cora_dir / "cora.cites"

    content_path.write_text(
        "p1 1 0 1 ClassB\n"
        "p2 0 1 0 ClassA\n"
        "p3 1 1 0 ClassB\n",
        encoding="utf-8",
    )
    # Gồm cạnh có hướng p1->p2, self-loop p1->p1 (bị loại), và id ngoài danh sách p999
    cites_path.write_text(
        "p1 p2\n"
        "p1 p1\n"
        "p2 p1\n"
        "p999 p1\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(data_module, "CORA_CONTENT_SHA256", sha256_file(content_path))
    monkeypatch.setattr(data_module, "CORA_CITES_SHA256", sha256_file(cites_path))

    bundle = load_dataset("cora", root=tmp_path, download=False)
    assert bundle.name == "cora"
    assert bundle.adjacency.shape == (3, 3)
    assert bundle.features.shape == (3, 3)
    assert bundle.n_clusters == 2
    # ClassA -> 0, ClassB -> 1 (sắp xếp chữ cái)
    assert bundle.labels.tolist() == [1, 0, 1]
    assert bundle.metadata["n_edges_undirected_no_diag"] == 1
    assert bundle.metadata["n_self_loops_in_source"] == 0
    np.testing.assert_allclose(
        bundle.adjacency.toarray(),
        [[0.0, 1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]],
    )

    # Sửa file để kiểm tra bắt lỗi checksum
    cites_path.write_text("p1 p3\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Checksum mismatch"):
        load_dataset("cora", root=tmp_path, download=False)


def test_sagsc_mat_loader_preserves_weights_and_self_loops(tmp_path, monkeypatch):
    sagsc_dir = tmp_path / "sagsc"
    sagsc_dir.mkdir()
    mat_tmp = tmp_path / "acm.mat"
    w = sparse.csc_matrix([[2.0, 3.0], [3.0, 0.0]])
    fea = sparse.csc_matrix([[1.0, 0.0], [0.0, 4.0]])
    gnd = np.array([[1], [2]])
    sio.savemat(mat_tmp, {"W": w, "fea": fea, "gnd": gnd})

    zip_path = sagsc_dir / "data.zip"
    with zipfile.ZipFile(zip_path, "w") as zf:
        zf.write(mat_tmp, arcname="data/acm.mat")
    monkeypatch.setattr(data_module, "SAGSC_ARCHIVE_SHA256", sha256_file(zip_path))

    bundle = load_dataset("ACM", root=tmp_path, download=False)
    assert bundle.name == "acm"
    assert bundle.metadata["n_self_loops_in_source"] == 1
    assert bundle.metadata["max_edge_weight"] == 3.0
    np.testing.assert_allclose(bundle.adjacency.toarray(), [[2.0, 3.0], [3.0, 0.0]])
    np.testing.assert_allclose(bundle.features, [[1.0, 0.0], [0.0, 4.0]])
    assert bundle.labels.tolist() == [0, 1]


@pytest.mark.skipif(
    not Path("data/sagsc/data.zip").exists() or not Path("data/cora/cora.content").exists(),
    reason="Cached datasets not present locally",
)
@pytest.mark.parametrize("name", SUPPORTED_DATASETS)
def test_cached_datasets_match_manifest(name):
    manifest = load_manifest("configs/datasets_manifest.json")["datasets"][name]
    bundle = load_dataset(name, root="data", download=False)
    assert bundle.adjacency.shape == (manifest["n_nodes"], manifest["n_nodes"])
    assert bundle.features.shape == (manifest["n_nodes"], manifest["n_features"])
    assert bundle.n_clusters == manifest["n_clusters"]
    assert bundle.metadata["n_edges_upper_tri_with_diag"] == manifest["n_edges_upper_tri_with_diag"]
    assert bundle.metadata["n_self_loops_in_source"] == manifest["n_self_loops_in_source"]
