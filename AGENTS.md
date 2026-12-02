# Repository Guidelines

## Project Structure & Module Organization

This is a Python 3.12 clustering research project. Reusable code belongs in `src/teamproject_clustering/`; the current package contains only a starter CLI. `docs/clustering-paper.md` is the project brief and defines the paper analysis, experiments, and submission requirements. `docs/clustering_plan.md` is the task-by-task plan for the three-person SAGSC project. Keep the original paper at `paper/paper.pdf`, one marimo experiment per file in `notebooks/`, and the final `Report.pdf` at the repository root. Keep large datasets on Hugging Face or Kaggle and link them from the README.

## Build, Test, and Development Commands

- `uv sync` creates the environment and installs the package from `pyproject.toml`.
- `uv run teamproject-clustering` runs the current starter CLI.
- `uv build` creates distribution artifacts in `dist/` when packaging needs checking.
- `uv run marimo edit notebooks/01_main_experiments.py` opens an experiment after marimo has been added as a dependency and the notebook exists.

There is no configured lint command or test suite yet. Add dependencies to `pyproject.toml` as the implementation requires them.

## Coding Style & Naming Conventions

Use four spaces for Python indentation, PEP 8 naming (`snake_case` for modules and functions, `PascalCase` for classes), and descriptive docstrings for important functions, parameters, and return values. Give each experiment its own numbered marimo file, such as `02_ablation_study.py`, with Markdown cells explaining each step. Fix random seeds and record dataset versions, hyperparameters, and library versions so results can be reproduced.

## Testing & Experiment Guidelines

No testing framework or coverage threshold is established. Add focused tests under `tests/` as `test_*.py` when implementing algorithms or metrics, and document the command used to run them. Before submitting an experiment, run every notebook cell from a clean state. Report at least three appropriate clustering metrics, compare reproduced results with the paper, and explain discrepancies. Track experiments in the public Weights & Biases project required by the brief.

## Commit & Pull Request Guidelines

There are no commits yet, so no established message convention exists. Use short imperative subjects, such as `Add spectral clustering baseline`. In pull requests, summarize the change, link an issue when applicable, list verification commands and results, and include affected notebook, Molab, and Weights & Biases links. Update the README index when adding experiments. Implement the paper's method independently; cite sources and do not copy the authors' code or figures.
