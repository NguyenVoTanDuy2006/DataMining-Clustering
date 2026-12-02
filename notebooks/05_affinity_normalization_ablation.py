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
        # E3 / AB2 — Affinity normalization ablation

        Compare Full with NoAffinityNorm on ACM and Wiki. The ablation compares
        spectral SVD on `D_M^(-1/2) Q` with SVD on `Q`, while keeping the other
        model choices fixed.

        ## Protocol and outputs

        Use the E1 dataset versions, `k`, and seeds 0–9; use `p = 2` for ACM and
        `p = 4` for Wiki. Reuse matching Full runs. Report ACC, NMI, and ARI,
        paired deltas by seed, mean ± standard deviation, and run provenance.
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

        This notebook is a scaffold. Add the Full/NoAffinityNorm configuration
        and paired analysis after the spectral module and shared runner are
        ready. No ablation results are recorded yet.
        """
    )
    return


if __name__ == "__main__":
    app.run()
