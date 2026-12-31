from pathlib import Path
import sys

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data.ingestion import load_raw_csv
from src.data.cleaning import clean_dataset
from src.analysis.reentry import detect_chart_runs, summarize_reentries


RAW = ROOT / "data" / "raw" / "Atlantic_South_Korea.csv"
CLEANED = ROOT / "data" / "processed" / "south_korea_top50_cleaned.csv"
TABLES = ROOT / "outputs" / "tables"


def verify_cleaned_reproducibility() -> dict:
    raw = load_raw_csv(RAW)
    cleaned, cleaning_report = clean_dataset(raw)
    persisted = pd.read_csv(CLEANED, parse_dates=["date"])
    counts = cleaned.groupby("date").size()

    checks = {
        "raw_rows": len(raw),
        "cleaned_rows_match": len(cleaned) == len(persisted),
        "cleaned_position_range_match": bool(
            cleaned["position"].between(1, 50).all()
        ),
        "cleaned_missing_values": int(cleaned.isna().sum().sum()),
        "all_dates_have_50": bool((counts == 50).all()),
        "exact_duplicate_rows_removed": cleaning_report[
            "exact_duplicate_rows_removed"
        ],
        "chart_key_duplicate_rows_removed": cleaning_report[
            "chart_key_duplicate_rows_removed"
        ],
    }
    if not all(
        checks[key]
        for key in (
            "cleaned_rows_match",
            "cleaned_position_range_match",
            "all_dates_have_50",
        )
    ):
        raise AssertionError(f"Cleaning invariant failure: {checks}")
    return checks


def verify_analytical_exports() -> dict:
    required_tables = [
        "chart_runs.csv",
        "chart_reentries.csv",
        "song_reentry_summary.csv",
        "artist_reentry_summary.csv",
        "reentry_gaps.csv",
        "run_momentum_kpis.csv",
        "initial_vs_reentry_momentum.csv",
        "fandom_intensity_leaderboard.csv",
        "album_comeback_advantage.csv",
    ]
    missing = [name for name in required_tables if not (TABLES / name).exists()]
    if missing:
        raise FileNotFoundError(f"Missing analytical exports: {missing}")

    cleaned = pd.read_csv(CLEANED, parse_dates=["date"])
    runs, reentries = detect_chart_runs(cleaned)
    recomputed_summary = summarize_reentries(runs)
    persisted_reentries = pd.read_csv(TABLES / "chart_reentries.csv")
    persisted_runs = pd.read_csv(TABLES / "chart_runs.csv")
    persisted_leaderboard = pd.read_csv(
        TABLES / "fandom_intensity_leaderboard.csv"
    )
    album_index = pd.read_csv(TABLES / "album_comeback_advantage.csv")

    checks = {
        "required_tables": len(required_tables),
        "chart_runs_match": len(runs) == len(persisted_runs),
        "chart_reentries_match": len(reentries) == len(persisted_reentries),
        "reentry_summary_songs_match": len(recomputed_summary)
        == len(pd.read_csv(TABLES / "song_reentry_summary.csv")),
        "leaderboard_rows": len(persisted_leaderboard),
        "leaderboard_top_song": persisted_leaderboard.iloc[0]["song"],
        "leaderboard_top_score": float(
            persisted_leaderboard.iloc[0]["fandom_intensity_proxy_score"]
        ),
        "album_advantage_index": float(
            album_index.iloc[0]["album_comeback_advantage_index_percent"]
        ),
    }
    if not all(
        checks[key]
        for key in (
            "chart_runs_match",
            "chart_reentries_match",
            "reentry_summary_songs_match",
        )
    ):
        raise AssertionError(f"Analytical export mismatch: {checks}")
    return checks


def main() -> None:
    print("Cleaning invariants:")
    print(verify_cleaned_reproducibility())
    print("Analytical export invariants:")
    print(verify_analytical_exports())


if __name__ == "__main__":
    main()
