# Quality and Reproducibility Checks

## Automated Test Suite

Run:

```powershell
py -m pytest -q
```

The suite covers cleaning, EDA summaries, re-entry detection, momentum KPIs, proxy calculations and Streamlit AppTest rendering.

## Source-Result Validation

Run:

```powershell
py scripts/validate_milestone7.py
```

The validator:

- Recreates cleaned data from the raw CSV.
- Checks cleaned row count and rank bounds.
- Checks all 555 observed dates have 50 entries.
- Verifies required analytical export files exist.
- Recomputes chart runs and re-entry counts.
- Checks persisted run, re-entry and song-summary counts.
- Reports the leaderboard and album-advantage totals.

## Dashboard

Run:

```powershell
py -m streamlit run app/Home.py
```

The local application can be checked at `http://127.0.0.1:8501`.

## Dependency Setup

Create an environment and install dependencies:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

No virtual environment or credentials are committed to GitHub.
