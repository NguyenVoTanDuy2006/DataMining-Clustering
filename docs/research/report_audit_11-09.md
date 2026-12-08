# Report Cross-Review & Numeric Audit (`11-09`)

- **Audited artifact**: `Report.pdf` (commit `bc983f0`, 8 pages total including References) and source LaTeX in `report/main.tex` + `report/sections/*.tex`.
- **Auditor**: Trung (`24127257`)
- **Date**: 2026-12-08
- **Locked reference sources**:
  - `configs/datasets_manifest.json`
  - `results/tables/runs_summary.csv` (230/230 runs, W&B audit passed)
  - `results/tables/locked_all_results.csv`
  - `results/tables/e2_runtime_summary.csv`
  - `results/tables/paper_reference.csv`
  - `results/evidence/author-code/comparison.csv`

---

## 1. Numeric Verification Summary (Tables IV–IX)

| Table | Label | Locked Source | Result | Notes |
|---|---|---|---|---|
| Table IV | `tab:dataset-stats` | `configs/datasets_manifest.json` | **PASS** | Exact match across ACM, DBLP, Wiki, Cora (`n`, `|E|`, `d`, `k`, class imbalance ratio). |
| Table V | `tab:e1-quality` | `runs_summary.csv` (`ddof=0`) & `paper_reference.csv` | **PASS (minor note)** | All 12 rows (ACM/DBLP/Wiki × 4 methods) match to 1 decimal place. Wiki K-Means NMI = `29.55` rounds half-up to `29.6` (consistent). Uses population SD (`ddof=0`); see Finding #3. |
| Table VI | `tab:e2-runtime` | `e2_runtime_summary.csv` & `paper_reference.csv` | **PASS** | Exact match across all 12 rows (mean runtime, SD, relative deviation %, speedup ratio vs SAGSC). |
| Table VII | `tab:e3-paired` | `runs_summary.csv` paired by seed (`ddof=1`) | **PASS** | Exact match across all 6 rows (ACM paired vs `E3_full`; Wiki paired vs `E1_full`, sample SD `ddof=1`). |
| Table VIII | `tab:e4-cora` | `runs_summary.csv` & `locked_all_results.csv` | **PASS** | Exact match across all 4 methods on Cora (ACC, NMI, ARI, runtime). |
| Table IX | `tab:author-code` | `results/evidence/author-code/comparison.csv` | **PASS** | Exact match across all 9 dataset–metric pairs (mean ± sample SD `ddof=1`, seeds 0–9). |

### Structural & Integrity Checks

- **Broken references / citations / placeholders**: **PASS** (`0` occurrences of `??`, `?]`, `TODO`, `PENDING`, `FIXME` in `Report.pdf`).
- **Labels & bibliography completeness**: **PASS** (23/23 `\label`s referenced; 8/8 `\bibitem`s cited — original SAGSC paper + 7 related references, meeting the ≥5 related references requirement).

---

## 2. Findings Requiring Action (Grouped by Severity)

### [BLOCKER] F1 — Page Count Below Rubric Requirement (`8` pages total vs `10–15` main pages)
- **Where**: `Report.pdf` (`pdfinfo`: 8 pages total, including Section VI References on page 8).
- **Rubric requirement** (`docs/requirement.md`): 10–15 pages of **main content excluding References and Appendices**.
- **Owner**: Duy (`D`) + Khang (`K`) + Trung (`T`) collaboratively.
- **Recommended fix**:
  1. Embed generated experiment figures (e.g., `results/figures/e2_runtime_comparison.png`, plus E1/E3/E4 comparison plots from notebooks 01/03/04/05) with concise analytical captions.
  2. Expand Methodology (e.g., compact worked numerical example of the quadratic kernel + implicit degree step, explicit pseudocode block for Algorithm 1 matching our solver/guardrails).
  3. Expand Section IV-B/E/F (per-dataset discrepancy breakdown for ACM vs DBLP vs Wiki, deeper discussion of Wiki's high class imbalance `45.11` and `m = 171` kernel width).

### [FIXED — Factual Accuracy] F2 — Overstatement on Wiki ARI in Abstract, Section IV-B, and Conclusion
- **Where**:
  - `report/sections/00_abstract.tex:7-8`: *"SAGSC leads the selected baselines in ACC, NMI, and ARI"*
  - `report/sections/04_experimental_reproduction.tex:80`: review wording where SAGSC's lead over baselines is summarized.
  - `report/sections/05_conclusion.tex:2-3`: *"achieved the highest ACC, NMI, and ARI among the tested methods on ACM, DBLP, Wiki, and Cora."*
- **Discrepancy against Table V (`tab:e1-quality`)**: On **Wiki**, `SGC + K-Means` achieves **ARI = `12.8 ± 0.8`**, which is **higher** than `SAGSC` **ARI = `11.3 ± 0.4`**. SAGSC leads ACC and NMI on all four datasets, and leads ARI on ACM, DBLP, and Cora — **not** ARI on Wiki.
- **Owner**: Duy (`D`) for Abstract & Conclusion; Khang (`K`) / Duy (`D`) for Section IV-B.
- **Recommended fix**: Qualify the claim accurately (e.g., *"leads in ACC and NMI across all four datasets and in ARI on ACM, DBLP, and Cora, while SGC+K-Means attains higher ARI on Wiki (12.8 vs. 11.3)"*).

### [FIXED] F3 — Mixed Standard Deviation Conventions (`ddof=0` vs `ddof=1`)
- **Where**: Tables V, VI, VIII use population SD (`ddof=0`, matching `runs_summary.csv`), whereas Tables VII and IX explicitly report sample SD (`ddof=1`).
- **Owner**: Khang (`K`) / Trung (`T`).
- **Recommended fix**: State the SD convention explicitly in the captions of Tables V, VI, and VIII (or standardize to a single convention across all tables and update captions accordingly).

### [FIXED] F4 — Author Name Diacritics Inconsistency
- **Where**: `report/main.tex:17-24` — `Lê Phúc Khang` uses Vietnamese diacritics while `Nguyen Thanh Trung` and `Nguyen Vo Tan Duy` omit diacritics.
- **Owner**: Duy (`D`).
- **Recommended fix**: Either use consistent ASCII (`Le Phuc Khang`, `Nguyen Thanh Trung`, `Nguyen Vo Tan Duy`) or consistent Vietnamese diacritics for all three authors.

### [FIXED] F5 — E4 Notebook Path Reference
- **Where**: `report/sections/04_experimental_reproduction.tex:146` cites `notebooks/py/04_new_dataset.py` while E2 cites `notebooks/ipynb/02_runtime_comparison.ipynb`.
- **Owner**: Trung (`T`) (apply when next rebuilding `Report.pdf` so `.tex` and `Report.pdf` stay in sync).
- **Recommended fix**: Update to `notebooks/ipynb/04_new_dataset.ipynb` to match the committed Colab notebook path convention.

### [FIXED] F6 — Missing IEEE Quotes on Two Bibliography Entries
- **Where**: `report/sections/06_references.tex:32-39` (`strehl2002cluster` and `hubert1985comparing`) omit ``...'' around article titles, unlike the other 6 entries.
- **Owner**: Duy (`D`).
- **Recommended fix**: Wrap both article titles in IEEE double quotes (` ``...'' `).

### [MINOR] F7 — Visual Evidence Density
- **Where**: `Report.pdf` currently includes only 1 figure (`Fig. 1`, TikZ pipeline) and no empirical result plots.
- **Owner**: Duy (`D`) / Khang (`K`) / Trung (`T`).
- **Recommended fix**: Include self-generated matplotlib figures (starting with `results/figures/e2_runtime_comparison.png` and E1/E3/E4 charts), which also addresses F1.

## Follow-up verification (12-09)

- Rebuilt the root `Report.pdf` from the IEEEtran sources. The PDF has 11 pages. Pages 1–10 are main content and the conclusion continues on page 11 before References. The 10–15 page requirement is satisfied. F1 is resolved.
- Added a worked example of the implicit affinity and its zero-bias case, and illustrated the runtime and paired-seed results using the group's existing E2 and E3 figures. F7 is addressed. The original LaTeX tables and archived experimental records match the previous version byte-for-byte. The rebuilt PDF retains the same representative Wiki ARI, AB3 gains and Cora ACC values. The final LaTeX log has no unresolved references, overfull boxes or build errors.
- From an unauthenticated HTTP client, the public GitHub repository and all six Colab paths returned HTTP 200. The six Colab files and their pinned checkout dependencies were checked in Git. The W&B project page and CoraData metadata endpoint returned HTTP 200. The prior W&B audit remains the evidence for run visibility and counts.
- README links and E1→E2 instructions were checked against the runner and experiment configuration. The ACM/DBLP/Wiki and Cora sources are pinned and documented with prior clean-download and checksum evidence in [the dataset source audit](dataset_sources.md). The archived run table still contains 230 successful final records, including 10 supplemental controls, with 60 matched E3 pairs.
