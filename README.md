# South Korea Top 50 Comeback Momentum Analysis

A synthetic-data data science project examining chart re-entry, comeback momentum, sustainability, content attributes, and an estimated fandom engagement proxy across the South Korea Top 50 playlist.

> **Synthetic-data notice:** The supplied dataset is simulated. Results describe patterns in this synthetic dataset and must not be presented as verified real-world K-pop market behavior.

## Workspace Status

Milestone 0 establishes the workspace and dataset baseline. The project follows milestone-by-milestone implementation.

## Milestone 1 Status

Data loading and cleaning are implemented. The cleaned dataset and quality report are available in `data/processed/`, with a snapshot completeness chart in `outputs/figures/`.

## Project Structure

```text
app/
data/
  raw/
  processed/
notebooks/
src/
  data/
  features/
  analysis/
  visualization/
reports/
outputs/
  figures/
  tables/
tests/
```

## Dataset

- Source: `data/raw/Atlantic_South_Korea.csv`
- Records: 27,800
- Fields: 10
- Date coverage: 18 May 2024 to 27 November 2025
- Observed snapshots: 555
- Known quality exceptions: 16 fully duplicate rows; 20 duplicate song-artist-date-position keys; four missing calendar dates; 554 dates contain 50 entries and one date contains 100

See `reports/data_inventory.md` for the detailed initial profile.

## Setup

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the Dashboard

```powershell
py -m streamlit run app/Home.py
```

On Windows, `run_dashboard.bat` can also start the dashboard.

## Quality and Reproducibility

Run all tests:

```powershell
py -m pytest -q
```

Run source-result reconciliation:

```powershell
py scripts/validate_milestone7.py
```

See `QUALITY_CHECKS.md` for complete setup and validation instructions.

## Final Reports

- `reports/research_paper.md`
- `reports/research_paper.docx`
- `reports/research_paper.pdf`
- `reports/executive_summary.md`
- `reports/executive_summary.pdf`

## Final HR Handover

See `reports/FINAL_HANDOVER.md` for verified repository links, deliverables, testing status and deployment instructions.

## Milestone Tracking

See `PROJECT_PROGRESS.md` and `CHANGELOG.md`.

