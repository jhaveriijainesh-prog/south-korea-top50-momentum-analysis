import pandas as pd
import pytest

from src.data.cleaning import clean_dataset, normalize_text
from src.data.ingestion import load_raw_csv
from src.data.quality import build_quality_report


def test_load_raw_csv_schema():
    frame = load_raw_csv("data/raw/Atlantic_South_Korea.csv")
    assert frame.shape == (27800, 10)
    assert "album_cover_url" in frame.columns


def test_load_raw_csv_missing_file():
    with pytest.raises(FileNotFoundError):
        load_raw_csv("data/raw/does_not_exist.csv")


def test_normalize_text_unicode_and_whitespace():
    assert normalize_text("  New   Song  ") == "New Song"
    assert normalize_text(None) == ""


def test_cleaning_removes_exact_and_chart_key_duplicates():
    frame = pd.DataFrame(
        [
            {
                "date": "01-01-2025",
                "position": 1,
                "song": "  Song ",
                "artist": " Artist ",
                "popularity": 80,
                "duration_ms": 180000,
                "album_type": "single",
                "total_tracks": 1,
                "is_explicit": False,
                "album_cover_url": "cover-a",
            },
            {
                "date": "01-01-2025",
                "position": 1,
                "song": "Song",
                "artist": "Artist",
                "popularity": 82,
                "duration_ms": 180000,
                "album_type": "single",
                "total_tracks": 1,
                "is_explicit": False,
                "album_cover_url": "cover-a",
            },
            {
                "date": "01-01-2025",
                "position": 1,
                "song": "Song",
                "artist": "Artist",
                "popularity": 82,
                "duration_ms": 180000,
                "album_type": "single",
                "total_tracks": 1,
                "is_explicit": False,
                "album_cover_url": "cover-a",
            },
        ]
    )
    cleaned, report = clean_dataset(frame)
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["popularity"] == 81
    assert report["exact_duplicate_rows_removed"] == 1
    assert report["chart_key_duplicate_rows_removed"] == 1
    assert cleaned.iloc[0]["duration_minutes"] == pytest.approx(3.0)


def test_real_dataset_cleaning_snapshot_total():
    raw = load_raw_csv("data/raw/Atlantic_South_Korea.csv")
    cleaned, report = clean_dataset(raw)

    counts = cleaned.groupby("date").size()
    assert len(cleaned) == 27750
    assert report["exact_duplicate_rows_removed"] == 16
    assert report["chart_key_duplicate_rows_removed"] == 34
    assert int(counts.loc[pd.Timestamp("2025-03-01")]) == 50
    assert int((counts > 50).sum()) == 0
    assert cleaned["position"].between(1, 50).all()


def test_quality_report_exposes_missing_dates():
    raw = load_raw_csv("data/raw/Atlantic_South_Korea.csv")
    cleaned, cleaning_report = clean_dataset(raw)
    report = build_quality_report(raw, cleaned, cleaning_report)

    assert "2025-03-14" in report["cleaned"]["missing_calendar_dates"]
    assert "2025-03-25" in report["cleaned"]["missing_calendar_dates"]
    assert report["cleaned"]["observed_snapshot_dates"] == 555
