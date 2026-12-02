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
        # E1 — Main clustering quality

        Compare SAGSC with K-Means on features, Spectral Clustering on the graph,
        and SGC plus K-Means on ACM, DBLP, and Wiki.

        ## Protocol

        Use the shared configuration and seeds 0–9. Report ACC, NMI, and ARI as
        mean ± standard deviation, and compare the reproduced values with the
        paper reference table. Keep each run linked to its config and W&B ID.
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

        This notebook is a scaffold. Connect the shared runner, dataset loader,
        metrics, and result table when those modules are available. No experiment
        results are recorded yet.
        """
    )
    return


if __name__ == "__main__":
    app.run()
