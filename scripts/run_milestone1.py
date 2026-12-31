import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data.cleaning import clean_dataset
from src.data.ingestion import load_raw_csv
from src.data.quality import write_quality_outputs


ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "Atlantic_South_Korea.csv"
PROCESSED_DIR = ROOT / "data" / "processed"
QUALITY_DIR = PROCESSED_DIR / "quality"
OUTPUTS_DIR = ROOT / "outputs"


def main() -> None:
    raw = load_raw_csv(RAW_PATH)
    cleaned, cleaning_report = clean_dataset(raw)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    cleaned_path = PROCESSED_DIR / "south_korea_top50_cleaned.csv"
    cleaned.to_csv(cleaned_path, index=False, date_format="%Y-%m-%d")

    quality_report = write_quality_outputs(
        raw, cleaned, cleaning_report, QUALITY_DIR
    )

    figure_dir = OUTPUTS_DIR / "figures"
    table_dir = OUTPUTS_DIR / "tables"
    figure_dir.mkdir(parents=True, exist_ok=True)
    table_dir.mkdir(parents=True, exist_ok=True)

    entries = pd.DataFrame(
        quality_report["cleaned"]["entries_per_observed_date"].items(),
        columns=["date", "entries"],
    )
    entries["date"] = pd.to_datetime(entries["date"])
    entries = entries.sort_values("date")
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot(entries["date"], entries["entries"], color="#2F80ED", linewidth=1)
    ax.axhline(50, color="#EB5757", linestyle="--", linewidth=1.5, label="Expected 50")
    ax.set_title("Daily Top 50 Snapshot Completeness")
    ax.set_xlabel("Snapshot date")
    ax.set_ylabel("Entries")
    ax.legend()
    fig.tight_layout()
    fig.savefig(figure_dir / "daily_snapshot_completeness.png", dpi=180)
    plt.close(fig)

    summary = pd.DataFrame(
        [
            {
                "metric": "Raw rows",
                "value": quality_report["raw"]["rows"],
            },
            {
                "metric": "Cleaned rows",
                "value": quality_report["cleaned"]["rows"],
            },
            {
                "metric": "Exact duplicates removed",
                "value": cleaning_report["exact_duplicate_rows_removed"],
            },
            {
                "metric": "Chart-key duplicates removed",
                "value": cleaning_report["chart_key_duplicate_rows_removed"],
            },
            {
                "metric": "Missing calendar dates",
                "value": len(quality_report["cleaned"]["missing_calendar_dates"]),
            },
        ]
    )
    summary.to_csv(table_dir / "milestone1_quality_summary.csv", index=False)

    print(json.dumps(quality_report, indent=2, default=str))


if __name__ == "__main__":
    import pandas as pd

    main()
