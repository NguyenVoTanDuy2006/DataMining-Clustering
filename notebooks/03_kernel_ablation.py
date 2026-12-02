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
        # E3 / AB1 — Kernel bias ablation

        Compare the Full model with the NoBias variant on ACM and Wiki. Full uses
        kernel bias `b = 1/√2`; NoBias uses `b = 0`.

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

        This notebook is a scaffold. Add the Full/NoBias configuration and
        paired analysis after the kernel and shared runner are ready. No ablation
        results are recorded yet.
        """
    )
    return


if __name__ == "__main__":
    app.run()
