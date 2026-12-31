import pandas as pd

from src.analysis.proxy import (
    album_comeback_advantage,
    calculate_fandom_proxy,
    min_max_normalize,
)


def test_min_max_normalize_constant_is_zero():
    result = min_max_normalize(pd.Series([5, 5, 5]))
    assert result.tolist() == [0.0, 0.0, 0.0]


def test_fandom_proxy_weights_and_sorting():
    reentry = pd.DataFrame([
        {"normalized_song": "a", "normalized_artist": "artist", "song": "A", "artist": "Artist", "reentry_count": 2, "initial_entry_date": pd.Timestamp("2025-01-01"), "total_chart_appearances": 10, "distinct_observed_runs": 3, "first_peak_position": 5, "best_peak_position": 2, "last_reentry_date": pd.Timestamp("2025-01-10")},
        {"normalized_song": "b", "normalized_artist": "artist", "song": "B", "artist": "Artist", "reentry_count": 0, "initial_entry_date": pd.Timestamp("2025-01-01"), "total_chart_appearances": 5, "distinct_observed_runs": 1, "first_peak_position": 10, "best_peak_position": 10, "last_reentry_date": pd.NaT},
    ])
    momentum = pd.DataFrame([
        {"normalized_song": "a", "normalized_artist": "artist", "song": "A", "artist": "Artist", "is_initial_entry": True, "popularity_supported": True, "popularity_change": 10, "rank_recovery_speed": 2, "momentum_spike_score": 20, "rank_jump": 5, "post_peak_retention_observed_days": 3},
        {"normalized_song": "b", "normalized_artist": "artist", "song": "B", "artist": "Artist", "is_initial_entry": True, "popularity_supported": False, "popularity_change": 0, "rank_recovery_speed": 0, "momentum_spike_score": 5, "rank_jump": 1, "post_peak_retention_observed_days": 1},
    ])
    frame = pd.DataFrame([
        {"normalized_song": "a", "normalized_artist": "artist", "song": "A", "artist": "Artist", "album_type": "single", "total_tracks": 1, "duration_minutes": 3.0, "is_explicit": False},
        {"normalized_song": "b", "normalized_artist": "artist", "song": "B", "artist": "Artist", "album_type": "album", "total_tracks": 10, "duration_minutes": 3.5, "is_explicit": True},
    ])
    proxy = calculate_fandom_proxy(reentry, momentum, frame)
    assert proxy.iloc[0]["normalized_song"] == "a"
    assert proxy.iloc[0]["fandom_intensity_proxy_score"] > proxy.iloc[1]["fandom_intensity_proxy_score"]


def test_album_advantage_handles_missing_group():
    frame = pd.DataFrame([{"normalized_song": "a", "normalized_artist": "artist", "album_type": "single", "total_tracks": 1, "duration_minutes": 3.0, "is_explicit": False, "song": "A", "artist": "Artist"}])
    momentum = pd.DataFrame([{"normalized_song": "a", "normalized_artist": "artist", "is_initial_entry": False, "momentum_spike_score": 10}])
    result = album_comeback_advantage(momentum, frame)
    assert result["album_mean_reentry_momentum"] != result["album_mean_reentry_momentum"]
