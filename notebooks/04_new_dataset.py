import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    from data import load_dataset
    from runner import aggregate_runs
    from tracking import load_runs

    return Path, aggregate_runs, load_dataset, load_runs, mo, np, pd, plt


@app.cell
def _(mo):
    mo.md(
        r"""
        # E4 — Evaluation on New Dataset (Cora)

        Evaluate **SAGSC** and the three baselines (**K-Means**, **SC**, **SGC + K-Means**)
        on **Cora** (Sen et al., 2008), a 7-class citation network not included in
        Table 2/3 of the SAGSC paper.

        ## Protocol

        - **Dataset**: Cora (`cora.content` & `cora.cites`, pinned LINQS/pygcn mirror,
          SHA-256 verified automatically by `data.load_dataset("cora")`).
        - **Hyperparameters**: `p = 2`, `k = 7`, `n_init = 20` (`k-means++`, `lloyd`),
          seeds `0–9` (40 total runs across 4 methods).
        - **Metrics**: ACC (Hungarian), NMI (`arithmetic`), ARI (reported in `%`),
          plus wall-clock runtime (seconds).
        """
    )
    return


@app.cell
def _(load_dataset, mo, pd):
    cora = load_dataset("cora", root="data", download=True)
    meta = cora.metadata
    stats_df = pd.DataFrame(
        [
            {
                "dataset": cora.name,
                "n_nodes": meta["n_nodes"],
                "n_edges_undirected": meta["n_edges_undirected_no_diag"],
                "n_features": meta["n_features"],
                "n_clusters": cora.n_clusters,
                "imbalance": meta["class_imbalance"],
                "edge_convention": meta["edge_convention"],
                "checksum_prefix": cora.checksum[:12],
            }
        ]
    )
    mo.vstack([mo.md("## Dataset Summary (Auto-verified)"), mo.ui.table(stats_df)])
    return (cora,)


@app.cell
def _(Path, aggregate_runs, load_runs, mo, pd):
    raw_e4 = load_runs("results/raw", stage="final", status="succeeded", experiment="E4")
    summary_csv = Path("results/tables/runs_summary.csv")

    if raw_e4:
        e4_agg = pd.DataFrame(aggregate_runs(raw_e4))
        src_note = f"Loaded {len(raw_e4)} succeeded E4 runs from `results/raw/final/`."
    elif summary_csv.exists():
        df_csv = pd.read_csv(summary_csv)
        df_csv = df_csv[(df_csv["experiment"] == "E4") & (df_csv["status"] == "succeeded")]
        rows = df_csv.to_dict(orient="records")
        e4_agg = pd.DataFrame(aggregate_runs(rows)) if rows else pd.DataFrame()
        src_note = f"Loaded {len(rows)} succeeded E4 runs from `results/tables/runs_summary.csv`."
    else:
        e4_agg = pd.DataFrame()
        src_note = "No E4 artifacts found yet."

    completed = int(e4_agg["n_runs"].sum()) if not e4_agg.empty else 0
    mo.vstack(
        [
            mo.md(
                f"## E4 Clustering Quality & Runtime\n\n{src_note}\n\n"
                f"**E4 completion**: `{completed} / 40` runs "
                f"(`kmeans` and `sgc_kmeans` completed; `sc` and `sagsc` pending Duy & Khang integration)."
            ),
            mo.ui.table(e4_agg) if not e4_agg.empty else mo.md("_No results yet._"),
        ]
    )
    return (e4_agg,)


@app.cell
def _(e4_agg, mo, np, plt):
    if e4_agg.empty:
        chart = mo.md("_No E4 results to plot yet._")
    else:
        metrics = ["acc_mean_pct", "nmi_mean_pct", "ari_mean_pct"]
        stds = ["acc_std_pct", "nmi_std_pct", "ari_std_pct"]
        labels = ["ACC (%)", "NMI (%)", "ARI (%)"]
        x = np.arange(len(metrics))
        width = 0.35

        fig, ax = plt.subplots(figsize=(7.2, 4.0))
        for idx, row in enumerate(e4_agg.itertuples()):
            vals = [getattr(row, m) for m in metrics]
            errs = [getattr(row, s) for s in stds]
            offset = (idx - (len(e4_agg) - 1) / 2.0) * width
            ax.bar(x + offset, vals, width, yerr=errs, capsize=4, label=row.method)
        ax.set_xticks(x)
        ax.set_xticklabels(labels)
        ax.set_ylabel("Score (%)")
        ax.set_ylim(0, 100)
        ax.set_title("E4 — Cora Clustering Quality (p=2, k=7, 10 seeds)")
        ax.legend()
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        fig.tight_layout()
        chart = fig
    chart
    return


@app.cell
def _(mo):
    mo.md(
        r"""
        ## Preliminary Observations & Generalization Limits

        1. **Strong benefit of 2-hop graph propagation on sparse bag-of-words features**:
           On Cora, `sgc_kmeans` (`p=2`) improves clustering quality dramatically over
           feature-only `kmeans` across all three metrics (ACC `34.7% → 58.0%`,
           NMI `16.7% → 48.1%`, ARI `9.5% → 35.5%`) while adding only ~0.44 s of
           runtime overhead.
        2. **Higher seed variance than DBLP**: Because Cora has 7 moderately imbalanced
           classes (ratio 4.54) and a much sparser graph (5,278 undirected edges vs.
           ~2.5M on DBLP), K-Means initialization exhibits noticeably larger standard
           deviation (`±4.3%` ACC on `sgc_kmeans` vs. `±0.0%` on DBLP).
        3. **Limits on generalization**: Cora is still a homophilic citation network
           similar in domain to ACM and DBLP; strong performance here does not guarantee
           similar gains on heterophilic graphs, heavily weighted graphs, or graphs with
           very large `k` where quadratic kernel dimension $m = \binom{k+2}{2}$ grows fast.
           Full conclusions await the remaining `sc` and `sagsc` runs.
        """
    )
    return


if __name__ == "__main__":
    app.run()
