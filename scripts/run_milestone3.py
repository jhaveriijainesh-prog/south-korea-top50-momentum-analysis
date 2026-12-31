from pathlib import Path
import sys

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.analysis.reentry import detect_chart_runs, summarize_reentries


PROCESSED = ROOT / "data" / "processed" / "south_korea_top50_cleaned.csv"
FIGURES = ROOT / "outputs" / "figures"
TABLES = ROOT / "outputs" / "tables"


def main() -> None:
    frame = pd.read_csv(PROCESSED, parse_dates=["date"])
    runs, reentries = detect_chart_runs(frame)
    song_summary = summarize_reentries(runs)

    TABLES.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)
    runs.to_csv(TABLES / "chart_runs.csv", index=False, date_format="%Y-%m-%d")
    reentries.to_csv(
        TABLES / "chart_reentries.csv", index=False, date_format="%Y-%m-%d"
    )
    song_summary.to_csv(
        TABLES / "song_reentry_summary.csv", index=False, date_format="%Y-%m-%d"
    )

    reentry_gaps = runs.sort_values(
        ["normalized_song", "normalized_artist", "run_number"]
    ).copy()
    reentry_gaps["previous_exit_date"] = reentry_gaps.groupby(
        ["normalized_song", "normalized_artist"], dropna=False
    )["exit_date"].shift()
    reentry_gaps = reentry_gaps[~reentry_gaps["is_initial_entry"]].copy()
    reentry_gaps["gap_days"] = (
        reentry_gaps["entry_date"] - reentry_gaps["previous_exit_date"]
    ).dt.days
    reentry_gaps = reentry_gaps[
        ["normalized_song", "normalized_artist", "song", "artist", "run_number",
         "previous_exit_date", "entry_date", "gap_days"]
    ].sort_values("gap_days")
    reentry_gaps.to_csv(
        TABLES / "reentry_gaps.csv", index=False, date_format="%Y-%m-%d"
    )

    artist_summary = (
        song_summary.groupby(
            ["normalized_artist", "artist"], as_index=False, dropna=False
        )
        .agg(
            songs=("normalized_song", "nunique"),
            reentry_count=("reentry_count", "sum"),
            total_chart_appearances=("total_chart_appearances", "sum"),
        )
        .sort_values(
            ["reentry_count", "total_chart_appearances", "normalized_artist"],
            ascending=[False, False, True],
        )
        .reset_index(drop=True)
    )
    artist_summary.to_csv(TABLES / "artist_reentry_summary.csv", index=False)

    top = song_summary.head(15).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.barh(top["song"], top["reentry_count"], color="#9B51E0")
    ax.set_title("Top 15 Songs by Detected Re-Entry Count")
    ax.set_xlabel("Re-entries")
    ax.set_ylabel("")
    fig.tight_layout()
    fig.savefig(FIGURES / "top_reentry_songs.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    gap_values = reentry_gaps["gap_days"].dropna()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(gap_values, bins=30, color="#27AE60", edgecolor="white")
    ax.set_title("Distribution of Re-Entry Gap Days")
    ax.set_xlabel("Calendar days since prior observed exit")
    ax.set_ylabel("Re-entry events")
    fig.tight_layout()
    fig.savefig(FIGURES / "reentry_gap_distribution.png", dpi=180)
    plt.close(fig)

    print(
        {
            "chart_runs": len(runs),
            "reentries": len(reentries),
            "songs_with_reentries": int(
                (song_summary["reentry_count"] > 0).sum()
            ),
        }
    )


if __name__ == "__main__":
    main()
