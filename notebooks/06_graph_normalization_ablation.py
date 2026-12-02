import marimo

app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
        # E3 / AB3 — Graph normalization ablation

        Compare symmetric graph normalization in Full with random-walk graph
        normalization on ACM and Wiki. Keep the remaining method and run
        settings fixed.

        ## Protocol and outputs

        Use the E1 dataset versions, `k`, and seeds 0–9; use `p = 2` for ACM and
        `p = 4` for Wiki. Reuse matching Full runs. Report ACC, NMI, and ARI,
        paired deltas by seed, mean ± standard deviation, and run provenance.
        Khang owns the graph/model implementation; Duy contributes to E3 review
        and summary.
        """
    )
    return


@app.cell
def _():
    import teamproject_clustering

    return (teamproject_clustering,)


@app.cell
def _(mo):
    mo.md(
        """
        ## Implementation status

        This notebook is a scaffold. Connect the two graph-normalization
        configurations and paired analysis after the graph/model interface and
        shared runner are ready. No ablation results are recorded yet.
        """
    )
    return


if __name__ == "__main__":
    app.run()
