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
        # E2 — Runtime comparison

        Compare runtime for SAGSC and the three baselines on ACM, DBLP, and Wiki.
        Reuse the valid E1 runs; E2 adds no new final runs.

        ## Protocol

        Read runtime and provenance from the E1 artifacts. State the machine,
        software versions, timer boundaries, and warm-up policy. Exclude data
        loading, metric calculation, and W&B upload from the measured interval.
        Compare with the paper's runtime table and explain machine-level limits.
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

        This notebook is a scaffold. Connect it to the public or reproducible E1
        artifacts after the run schema and artifact access path are finalized.
        No runtime comparison is recorded yet.
        """
    )
    return


if __name__ == "__main__":
    app.run()
