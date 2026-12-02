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
        # E4 — Evaluation on Cora

        Evaluate SAGSC and the three baselines on Cora, the new dataset in the
        reproduction plan.

        ## Protocol and outputs

        Use `p = 2`, `k = 7`, and seeds 0–9 for all four methods. Report ACC,
        NMI, and ARI with mean ± standard deviation. Discuss at least two
        observations from the results and state limits on generalization.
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

        This notebook is a scaffold. Connect the Cora loader, shared runner, and
        metrics when their interfaces are ready. No Cora results are recorded
        yet.
        """
    )
    return


if __name__ == "__main__":
    app.run()
