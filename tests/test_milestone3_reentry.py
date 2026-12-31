import pandas as pd

from src.analysis.reentry import detect_chart_runs, summarize_reentries


def run_frame():
    return pd.DataFrame(
        [
            {
                "date": pd.Timestamp("2025-01-01"),
                "position": 10,
                "normalized_song": "song a",
                "normalized_artist": "artist a",
                "song": "Song A",
                "artist": "Artist A",
            },
            {
                "date": pd.Timestamp("2025-01-02"),
                "position": 8,
                "normalized_song": "song a",
                "normalized_artist": "artist a",
                "song": "Song A",
                "artist": "Artist A",
            },
            {
                "date": pd.Timestamp("2025-01-03"),
                "position": 1,
                "normalized_song": "song b",
                "normalized_artist": "artist b",
                "song": "Song B",
                "artist": "Artist B",
            },
            {
                "date": pd.Timestamp("2025-01-04"),
                "position": 5,
                "normalized_song": "song a",
                "normalized_artist": "artist a",
                "song": "Song A",
                "artist": "Artist A",
            },
        ]
    )


def test_initial_entry_and_reentry():
    frame = run_frame()
    runs, reentries = detect_chart_runs(frame)
    runs = runs[runs["normalized_song"] == "song a"]
    reentries = reentries[reentries["normalized_song"] == "song a"]
    assert len(runs) == 2
    assert len(reentries) == 1
    assert bool(runs.iloc[0]["is_initial_entry"]) is True
    assert bool(runs.iloc[1]["is_initial_entry"]) is False
    assert runs.iloc[1]["entry_date"] == pd.Timestamp("2025-01-04")


def test_missing_date_does_not_create_exit():
    frame = pd.DataFrame(
        [
            {
                "date": pd.Timestamp("2025-01-01"),
                "position": 10,
                "normalized_song": "song a",
                "normalized_artist": "artist a",
                "song": "Song A",
                "artist": "Artist A",
            },
            {
                "date": pd.Timestamp("2025-01-03"),
                "position": 9,
                "normalized_song": "song a",
                "normalized_artist": "artist a",
                "song": "Song A",
                "artist": "Artist A",
            },
        ]
    )
    runs, reentries = detect_chart_runs(frame)
    assert len(runs) == 1
    assert len(reentries) == 0


def test_song_summary_reentry_count():
    runs, _ = detect_chart_runs(run_frame())
    runs = runs[runs["normalized_song"] == "song a"]
    summary = summarize_reentries(runs)
    assert len(summary) == 1
    assert int(summary.iloc[0]["reentry_count"]) == 1
