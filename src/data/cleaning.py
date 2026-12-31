import unicodedata

import pandas as pd


CHART_KEY = ["date", "position"]


def normalize_text(value: object) -> str:
    if value is None or pd.isna(value):
        return ""
    text = unicodedata.normalize("NFKC", str(value))
    return " ".join(text.strip().split())


def clean_dataset(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    cleaned = frame.copy()
    initial_rows = len(cleaned)

    cleaned["date"] = pd.to_datetime(
        cleaned["date"], format="%d-%m-%Y", errors="coerce"
    )
    cleaned["position"] = pd.to_numeric(cleaned["position"], errors="coerce")
    cleaned["popularity"] = pd.to_numeric(cleaned["popularity"], errors="coerce")
    cleaned["duration_ms"] = pd.to_numeric(cleaned["duration_ms"], errors="coerce")
    cleaned["total_tracks"] = pd.to_numeric(
        cleaned["total_tracks"], errors="coerce"
    )

    cleaned["song"] = cleaned["song"].map(normalize_text)
    cleaned["artist"] = cleaned["artist"].map(normalize_text)
    cleaned["normalized_song"] = cleaned["song"].str.casefold()
    cleaned["normalized_artist"] = cleaned["artist"].str.casefold()
    cleaned["album_type"] = cleaned["album_type"].map(normalize_text).str.lower()
    cleaned["is_explicit"] = cleaned["is_explicit"].astype(str).str.lower().isin(
        ["true", "1", "yes"]
    )

    cleaned["duration_minutes"] = cleaned["duration_ms"] / 60_000

    invalid_dates = int(cleaned["date"].isna().sum())
    invalid_positions = int(
        (~cleaned["position"].between(1, 50)).fillna(True).sum()
    )

    exact_duplicate_rows = int(cleaned.duplicated(keep="first").sum())
    cleaned = cleaned.drop_duplicates(keep="first")

    chart_key_duplicate_rows = int(cleaned.duplicated(CHART_KEY, keep="first").sum())
    cleaned = (
        cleaned.groupby(CHART_KEY, as_index=False, dropna=False)
        .agg(
            popularity=("popularity", "median"),
            duration_ms=("duration_ms", "median"),
            duration_minutes=("duration_minutes", "median"),
            album_type=("album_type", "first"),
            total_tracks=("total_tracks", "median"),
            is_explicit=("is_explicit", "first"),
            song=("song", "first"),
            artist=("artist", "first"),
            normalized_song=("normalized_song", "first"),
            normalized_artist=("normalized_artist", "first"),
            album_cover_url=("album_cover_url", "first")
            if "album_cover_url" in cleaned.columns
            else ("normalized_song", "first"),
        )
    )
    cleaned["popularity"] = cleaned["popularity"].round().astype("Int64")
    cleaned["duration_ms"] = cleaned["duration_ms"].round().astype("Int64")
    cleaned["total_tracks"] = cleaned["total_tracks"].round().astype("Int64")
    cleaned["date"] = pd.to_datetime(cleaned["date"])
    cleaned = cleaned.sort_values(["date", "position"], kind="stable").reset_index(
        drop=True
    )

    report = {
        "initial_rows": initial_rows,
        "exact_duplicate_rows_removed": exact_duplicate_rows,
        "chart_key_duplicate_rows_removed": chart_key_duplicate_rows,
        "invalid_dates": invalid_dates,
        "invalid_positions": invalid_positions,
        "final_rows": len(cleaned),
        "rows_removed": initial_rows - len(cleaned),
    }
    return cleaned, report
