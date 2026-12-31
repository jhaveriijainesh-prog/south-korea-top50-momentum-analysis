import numpy as np
import pandas as pd


def _slope(values: pd.Series) -> float:
    if len(values) < 2:
        return 0.0
    x = np.arange(len(values), dtype=float)
    y = values.astype(float).to_numpy()
    if np.isclose(y.std(), 0):
        return 0.0
    return float(np.polyfit(x, y, 1)[0])


def calculate_momentum(frame: pd.DataFrame, runs: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, run in runs.iterrows():
        run_frame = frame[
            (frame["normalized_song"] == run["normalized_song"])
            & (frame["normalized_artist"] == run["normalized_artist"])
            & (frame["date"] >= run["entry_date"])
        ]
        if pd.notna(run["exit_date"]):
            run_frame = run_frame[run_frame["date"] <= run["exit_date"]]
        run_frame = run_frame.sort_values("date")
        if run_frame.empty:
            continue

        entry_row = run_frame.iloc[0]
        entry_rank = int(entry_row["position"])
        peak_value = int(run_frame["position"].min())
        peak_rows = run_frame[run_frame["position"] == peak_value]
        peak_row = peak_rows.iloc[0]
        days_to_peak = int((peak_row["date"] - entry_row["date"]).days)

        entry_popularity = float(entry_row["popularity"])
        peak_popularity = float(
            run_frame.loc[run_frame["date"] == peak_row["date"], "popularity"].iloc[0]
        )
        popularity_change = peak_popularity - entry_popularity
        popularity_supported = bool(
            run_frame["popularity"].nunique(dropna=True) >= 2
        )
        if not popularity_supported:
            popularity_change = 0.0

        rank_jump = entry_rank - peak_value
        rank_jump_score = 100.0 * rank_jump / 49.0
        popularity_score = (
            100.0 * max(0.0, popularity_change) / 100.0
            if popularity_supported
            else 0.0
        )
        momentum_score = 0.70 * rank_jump_score + 0.30 * popularity_score
        momentum_score = float(np.clip(momentum_score, 0.0, 100.0))

        peak_index = run_frame.index.get_loc(peak_rows.index[0])
        post_peak = run_frame.iloc[peak_index + 1 :]
        post_peak_retention = int(len(post_peak))
        rank_decay_speed = float(_slope(post_peak["position"]))
        rank_volatility = (
            float(post_peak["position"].std(ddof=0))
            if len(post_peak) > 0
            else 0.0
        )

        rows.append(
            {
                "normalized_song": run["normalized_song"],
                "normalized_artist": run["normalized_artist"],
                "song": run["song"],
                "artist": run["artist"],
                "run_number": int(run["run_number"]),
                "is_initial_entry": bool(run["is_initial_entry"]),
                "entry_date": entry_row["date"],
                "exit_date": run["exit_date"],
                "entry_rank": entry_rank,
                "peak_rank": peak_value,
                "rank_jump": rank_jump,
                "rank_recovery_days": days_to_peak,
                "rank_recovery_speed": (
                    float(rank_jump / days_to_peak) if days_to_peak > 0 else 0.0
                ),
                "peak_popularity": peak_popularity,
                "entry_popularity": entry_popularity,
                "popularity_change": popularity_change,
                "popularity_supported": popularity_supported,
                "momentum_spike_score": momentum_score,
                "post_comeback_retention_observed_days": int(
                    len(run_frame)
                ),
                "post_peak_retention_observed_days": post_peak_retention,
                "rank_decay_speed": rank_decay_speed,
                "post_peak_rank_volatility": rank_volatility,
            }
        )

    return pd.DataFrame(rows)


def compare_entry_types(momentum: pd.DataFrame) -> pd.DataFrame:
    if momentum.empty:
        return pd.DataFrame()
    return (
        momentum.groupby("is_initial_entry")
        .agg(
            runs=("run_number", "size"),
            mean_momentum_spike_score=("momentum_spike_score", "mean"),
            median_momentum_spike_score=("momentum_spike_score", "median"),
            mean_rank_jump=("rank_jump", "mean"),
            median_rank_jump=("rank_jump", "median"),
            mean_recovery_days=("rank_recovery_days", "mean"),
            mean_post_peak_retention=("post_peak_retention_observed_days", "mean"),
            mean_rank_decay_speed=("rank_decay_speed", "mean"),
            mean_post_peak_volatility=("post_peak_rank_volatility", "mean"),
        )
        .reset_index()
    )
