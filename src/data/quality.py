from pathlib import Path

import pandas as pd


def build_quality_report(raw: pd.DataFrame, cleaned: pd.DataFrame, cleaning_report: dict) -> dict:
    raw_dates = pd.to_datetime(raw["date"], format="%d-%m-%Y", errors="coerce")
    cleaned_dates = cleaned["date"]
    observed_dates = pd.DatetimeIndex(sorted(cleaned_dates.unique()))
    full_calendar = pd.date_range(observed_dates.min(), observed_dates.max(), freq="D")
    missing_calendar_dates = full_calendar.difference(observed_dates)
    entries_per_date = cleaned.groupby("date").size()

    raw_counts = raw.assign(_parsed=raw_dates).groupby("_parsed").size()
    cleaned_counts = cleaned.groupby("date").size()

    return {
        "raw": {
            "rows": len(raw),
            "columns": len(raw.columns),
            "missing_values_by_column": raw.isna().sum().to_dict(),
            "fully_duplicate_rows": int(raw.duplicated().sum()),
            "duplicate_chart_keys": int(
                raw.duplicated(
                    ["date", "position", "song", "artist"], keep="first"
                ).sum()
            ),
            "observed_snapshot_dates": int(raw_dates.nunique()),
            "calendar_span_days": int(
                (raw_dates.max() - raw_dates.min()).days + 1
            ),
            "missing_calendar_dates": [
                date.strftime("%Y-%m-%d") for date in missing_calendar_dates
            ],
            "entries_per_observed_date": {
                date.strftime("%Y-%m-%d"): int(count)
                for date, count in raw_counts.items()
            },
        },
        "cleaned": {
            "rows": len(cleaned),
            "observed_snapshot_dates": int(cleaned_dates.nunique()),
            "missing_calendar_dates": [
                date.strftime("%Y-%m-%d") for date in missing_calendar_dates
            ],
            "entries_per_observed_date": {
                date.strftime("%Y-%m-%d"): int(count)
                for date, count in cleaned_counts.items()
            },
            "dates_below_50": int((cleaned_counts < 50).sum()),
            "dates_above_50": int((cleaned_counts > 50).sum()),
            "duplicate_chart_keys": int(
                cleaned.duplicated(
                    ["date", "position"],
                    keep="first",
                ).sum()
            ),
            "unique_songs": int(cleaned["normalized_song"].nunique()),
            "unique_artists": int(cleaned["normalized_artist"].nunique()),
            "missing_values_by_column": cleaned.isna().sum().to_dict(),
        },
        "cleaning": cleaning_report,
    }


def write_quality_outputs(
    raw: pd.DataFrame, cleaned: pd.DataFrame, cleaning_report: dict, output_dir: str | Path
) -> dict:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    report = build_quality_report(raw, cleaned, cleaning_report)

    pd.Series(report["raw"]["missing_calendar_dates"], name="missing_calendar_date").to_csv(
        output / "missing_calendar_dates.csv", index=False
    )
    pd.DataFrame(
        {
            "date": list(report["cleaned"]["entries_per_observed_date"]),
            "entries": list(report["cleaned"]["entries_per_observed_date"].values()),
        }
    ).to_csv(output / "entries_per_date.csv", index=False)

    import json

    (output / "data_quality.json").write_text(
        json.dumps(report, indent=2, default=str), encoding="utf-8"
    )

    lines = [
        "# Milestone 1 Data Quality Report",
        "",
        "## Cleaning Summary",
        "",
        f"- Initial rows: {report['cleaning']['initial_rows']}",
        f"- Exact duplicate rows removed: {report['cleaning']['exact_duplicate_rows_removed']}",
        f"- Chart-key duplicate rows removed: {report['cleaning']['chart_key_duplicate_rows_removed']}",
        f"- Final rows: {report['cleaning']['final_rows']}",
        f"- Invalid dates: {report['cleaning']['invalid_dates']}",
        f"- Invalid positions: {report['cleaning']['invalid_positions']}",
        "",
        "## Coverage",
        "",
        f"- Observed cleaned snapshot dates: {report['cleaned']['observed_snapshot_dates']}",
        f"- Dates below 50 entries: {report['cleaned']['dates_below_50']}",
        f"- Dates above 50 entries: {report['cleaned']['dates_above_50']}",
        f"- Unique normalized songs: {report['cleaned']['unique_songs']}",
        f"- Unique normalized artists: {report['cleaned']['unique_artists']}",
        "",
        "## Missing Calendar Dates",
        "",
    ]
    lines.extend(
        f"- {date}" for date in report["cleaned"]["missing_calendar_dates"]
    )
    (output / "data_quality.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report
