# South Korea Top 50 Comeback Momentum Analysis

Interactive data science portfolio project for synthetic South Korea Top 50 playlist analysis.

> **Synthetic-data notice:** The supplied dataset is simulated. All findings describe synthetic chart patterns and must not be presented as verified real-world K-pop market behavior or direct fandom measurement.

## HR Project Summary

This project examines:

- Chart re-entry and repeated comeback runs
- Rank recovery, retention and momentum
- Single versus album content
- Explicit versus clean content
- Estimated fandom engagement through a transparent proxy

## Key Deliverables

| Deliverable | Link |
|---|---|
| Interactive dashboard | [Run locally](#run-the-dashboard) |
| Executive summary PDF | [reports/executive_summary.pdf](reports/executive_summary.pdf) |
| Research paper PDF | [reports/research_paper.pdf](reports/research_paper.pdf) |
| Research paper DOCX | [reports/research_paper.docx](reports/research_paper.docx) |
| Synthetic raw dataset | [data/raw/Atlantic_South_Korea.csv](data/raw/Atlantic_South_Korea.csv) |
| Cleaned dataset | [data/processed/south_korea_top50_cleaned.csv](data/processed/south_korea_top50_cleaned.csv) |
| Final HR handover | [reports/FINAL_HANDOVER.md](reports/FINAL_HANDOVER.md) |

## Verified Analytical Results

- 27,750 cleaned observations across 555 observed snapshot dates
- 1,415 chart runs and 878 re-entry events
- 231 normalized songs have at least one re-entry
- Median re-entry gap: 3 calendar days
- Album re-entry mean momentum: 5.853
- Single re-entry mean momentum: 4.814
- Album Comeback Advantage Index: +21.592%
- Fandom proxy leader: “Our Blues, Our Life,” 41.132

## Dashboard Features

- Executive KPIs and coverage overview
- Chart re-entry timeline and gap analysis
- Momentum leaders and entry-versus-re-entry comparison
- Album, explicit-content and duration analysis
- Fandom intensity proxy leaderboard
- Data-quality and methodology documentation
- Date, artist, song, re-entry-count and album-type filters

## Run the Dashboard

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m streamlit run app/Home.py
```

On Windows, `run_dashboard.bat` can also start the dashboard.

## Verify the Project

```powershell
py -m pytest -q
py scripts/validate_milestone7.py
```

The project has 25 passing automated tests and source/export reconciliation coverage. See [QUALITY_CHECKS.md](QUALITY_CHECKS.md).

## Repository Scope

The repository includes the synthetic dataset, cleaning and analysis modules, dashboard, tests, analytical exports, figures, research reports and HR handover documentation. It does not contain credentials or live external-data integrations.

