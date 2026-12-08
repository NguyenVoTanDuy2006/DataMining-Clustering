import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path
    import marimo as mo
    import matplotlib.pyplot as plt
    import pandas as pd

    from runner import aggregate_runs
    from tracking import load_runs

    return Path, aggregate_runs, load_runs, mo, pd, plt


@app.cell
def _(mo):
    mo.md(
        r"""
        # E2 — Runtime Comparison

        Compare wall-clock execution time for **SAGSC** and the three baselines
        (**K-Means**, **SC**, **SGC + K-Means**) on **ACM**, **DBLP**, and **Wiki**.
        Per the group plan, E2 **reuses valid `stage == "final"` runs from E1**
        and adds zero synthetic or duplicate runs.

        ## Timing Protocol (`docs/research/runtime_protocol.md`)

        - **Measured interval**: `time.perf_counter()` from in-RAM `DatasetBundle`
          (`adjacency` CSR `float64`, `features` dense `float64`) to predicted cluster labels.
        - **Excluded**: file download/read, SHA-256 verification, metric calculation
          (`ACC`, `NMI`, `ARI`), local JSON/CSV persistence, and W&B logging.
        - **Warm-up**: 1 untimed warm-up execution per `(dataset, method, variant)`
          before the 10 timed seeds (`0..9`).
        - **Comparability limit**: Paper Table 5 runs on TensorFlow with a 12 GB GPU
          and analyzes randomized SVD, whereas this reproduction runs on CPU with
          NumPy/SciPy (PROPACK SVD for `subspace.py`) and scikit-learn. Direct
          comparisons therefore focus on **relative ranking and speedup ratios** on
          the same machine.
        """
    )
    return


@app.cell
def _(Path, aggregate_runs, load_runs, pd):
    raw_runs = load_runs("results/raw", stage="final", status="succeeded", experiment="E1")
    summary_csv = Path("results/tables/runs_summary.csv")
    paper_csv = Path("results/tables/paper_reference.csv")

    if raw_runs:
        e1_agg = pd.DataFrame(aggregate_runs(raw_runs))
        source_note = f"Loaded {len(raw_runs)} succeeded E1 runs from `results/raw/final/`."
    elif summary_csv.exists():
        df_csv = pd.read_csv(summary_csv)
        df_csv = df_csv[(df_csv["experiment"] == "E1") & (df_csv["status"] == "succeeded")]
        rows = df_csv.to_dict(orient="records")
        e1_agg = pd.DataFrame(aggregate_runs(rows)) if rows else pd.DataFrame()
        source_note = f"Loaded {len(rows)} succeeded E1 runs from `results/tables/runs_summary.csv`."
    else:
        e1_agg = pd.DataFrame()
        source_note = "No E1 artifacts found yet."

    paper_df = pd.read_csv(paper_csv) if paper_csv.exists() else pd.DataFrame()
    return e1_agg, paper_df, source_note


@app.cell
def _(e1_agg, mo, paper_df, pd, source_note):
    expected_total = 120
    completed = int(e1_agg["n_runs"].sum()) if not e1_agg.empty else 0

    if not e1_agg.empty and not paper_df.empty:
        merged = pd.merge(
            paper_df[["dataset", "method", "runtime_mean_s", "runtime_std_s"]].rename(
                columns={
                    "runtime_mean_s": "paper_time_s",
                    "runtime_std_s": "paper_std_s",
                }
            ),
            e1_agg[["dataset", "method", "n_runs", "runtime_mean_s", "runtime_std_s"]].rename(
                columns={
                    "runtime_mean_s": "group_time_s",
                    "runtime_std_s": "group_std_s",
                }
            ),
            on=["dataset", "method"],
            how="left",
        )
        merged["rel_dev_pct"] = (
            (merged["group_time_s"] - merged["paper_time_s"])
            / merged["paper_time_s"]
            * 100.0
        ).round(1)
    else:
        merged = paper_df[["dataset", "method", "runtime_mean_s", "runtime_std_s"]].copy()

    mo.vstack(
        [
            mo.md(
                f"## Artifact Coverage\n\n{source_note}\n\n"
                f"**E1 completion**: `{completed} / {expected_total}` runs "
                f"(remaining cells stay `NaN` until ACM/Wiki, SC, and SAGSC runs are added)."
            ),
            mo.ui.table(merged),
        ]
    )
    return (merged,)


@app.cell
def _(e1_agg, mo, plt):
    if e1_agg.empty:
        fig_out = mo.md("_No completed E1 runtime data available to plot yet._")
    else:
        fig, ax = plt.subplots(figsize=(7, 3.8))
        labels = [f"{r.dataset}\n{r.method}" for r in e1_agg.itertuples()]
        ax.bar(
            labels,
            e1_agg["runtime_mean_s"],
            yerr=e1_agg["runtime_std_s"],
            capsize=4,
            color="#3b82f6",
        )
        ax.set_ylabel("Wall-clock runtime (seconds)")
        ax.set_title("E2 — Group CPU Runtime (Available E1 Final Runs)")
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        fig.tight_layout()
        fig_out = fig
    fig_out
    return


if __name__ == "__main__":
    app.run()
