import pandas as pd


def dataset_summary(frame: pd.DataFrame) -> dict:
    return {
        "rows": int(len(frame)),
        "observed_dates": int(frame["date"].nunique()),
        "unique_normalized_songs": int(frame["normalized_song"].nunique()),
        "unique_normalized_artists": int(frame["normalized_artist"].nunique()),
        "minimum_date": frame["date"].min().strftime("%Y-%m-%d"),
        "maximum_date": frame["date"].max().strftime("%Y-%m-%d"),
        "mean_position": float(frame["position"].mean()),
        "median_position": float(frame["position"].median()),
        "mean_popularity": float(frame["popularity"].mean()),
        "median_popularity": float(frame["popularity"].median()),
        "mean_duration_minutes": float(frame["duration_minutes"].mean()),
    }


def top_entities(frame: pd.DataFrame, column: str, limit: int = 15) -> pd.DataFrame:
    counts = (
        frame.groupby(column)
        .agg(
            chart_appearances=("position", "size"),
            average_rank=("position", "mean"),
            best_rank=("position", "min"),
            average_popularity=("popularity", "mean"),
        )
        .sort_values(
            ["chart_appearances", "average_rank"], ascending=[False, True]
        )
        .head(limit)
        .reset_index()
    )
    return counts


def content_summary(frame: pd.DataFrame) -> pd.DataFrame:
    return (
        frame.groupby(["album_type", "is_explicit"], observed=True)
        .agg(
            chart_appearances=("position", "size"),
            mean_rank=("position", "mean"),
            median_rank=("position", "median"),
            mean_popularity=("popularity", "mean"),
            median_popularity=("popularity", "median"),
            mean_duration_minutes=("duration_minutes", "mean"),
        )
        .reset_index()
    )
