import pandas as pd

from src.analysis.eda import content_summary, dataset_summary, top_entities


def sample_frame():
    return pd.DataFrame(
        {
            "date": pd.to_datetime(["2025-01-01"] * 4),
            "position": [1, 2, 3, 4],
            "popularity": [90, 80, 70, 60],
            "duration_minutes": [3.0, 3.5, 4.0, 4.5],
            "normalized_song": ["song a", "song a", "song b", "song b"],
            "normalized_artist": ["artist a", "artist a", "artist b", "artist b"],
            "album_type": ["single", "single", "album", "album"],
            "is_explicit": [False, True, False, True],
            "total_tracks": [1, 1, 12, 12],
        }
    )


def test_dataset_summary():
    summary = dataset_summary(sample_frame())
    assert summary["rows"] == 4
    assert summary["observed_dates"] == 1
    assert summary["unique_normalized_songs"] == 2
    assert summary["mean_position"] == 2.5


def test_top_entities_is_sorted_and_aggregated():
    top = top_entities(sample_frame(), "normalized_song", limit=2)
    assert top["chart_appearances"].tolist() == [2, 2]
    assert set(top.columns) >= {"normalized_song", "chart_appearances", "best_rank"}


def test_content_summary_groups_album_and_explicit():
    content = content_summary(sample_frame())
    assert len(content) == 4
    assert {"single", "album"} <= set(content["album_type"])
