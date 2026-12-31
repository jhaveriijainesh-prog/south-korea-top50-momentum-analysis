import pandas as pd

from src.analysis.momentum import calculate_momentum, compare_entry_types


def test_momentum_rank_jump_and_recovery():
    frame = pd.DataFrame(
        [
            {"normalized_song": "song", "normalized_artist": "artist", "song": "Song", "artist": "Artist", "date": pd.Timestamp("2025-01-01"), "position": 20, "popularity": 70},
            {"normalized_song": "song", "normalized_artist": "artist", "song": "Song", "artist": "Artist", "date": pd.Timestamp("2025-01-03"), "position": 10, "popularity": 80},
            {"normalized_song": "song", "normalized_artist": "artist", "song": "Song", "artist": "Artist", "date": pd.Timestamp("2025-01-05"), "position": 15, "popularity": 75},
        ]
    )
    runs = pd.DataFrame(
        [{
            "normalized_song": "song",
            "normalized_artist": "artist",
            "song": "Song",
            "artist": "Artist",
            "run_number": 1,
            "is_initial_entry": True,
            "entry_date": pd.Timestamp("2025-01-01"),
            "exit_date": pd.Timestamp("2025-01-05"),
        }]
    )
    momentum = calculate_momentum(frame, runs)
    assert len(momentum) == 1
    assert momentum.iloc[0]["rank_jump"] == 10
    assert momentum.iloc[0]["rank_recovery_days"] == 2
    assert momentum.iloc[0]["rank_recovery_speed"] == 5
    assert momentum.iloc[0]["post_peak_retention_observed_days"] == 1
    assert bool(momentum.iloc[0]["popularity_supported"]) is True


def test_static_popularity_not_supported():
    frame = pd.DataFrame(
        [
            {"normalized_song": "song", "normalized_artist": "artist", "song": "Song", "artist": "Artist", "date": pd.Timestamp("2025-01-01"), "position": 20, "popularity": 70},
            {"normalized_song": "song", "normalized_artist": "artist", "song": "Song", "artist": "Artist", "date": pd.Timestamp("2025-01-02"), "position": 19, "popularity": 70},
        ]
    )
    runs = pd.DataFrame([{
        "normalized_song": "song", "normalized_artist": "artist", "song": "Song", "artist": "Artist",
        "run_number": 1, "is_initial_entry": True, "entry_date": pd.Timestamp("2025-01-01"),
        "exit_date": pd.Timestamp("2025-01-02"),
    }])
    momentum = calculate_momentum(frame, runs)
    assert bool(momentum.iloc[0]["popularity_supported"]) is False
    assert momentum.iloc[0]["popularity_change"] == 0


def test_compare_entry_types_handles_empty():
    assert compare_entry_types(pd.DataFrame()).empty
