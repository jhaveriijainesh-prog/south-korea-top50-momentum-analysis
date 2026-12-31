import pandas as pd


def min_max_normalize(series: pd.Series) -> pd.Series:
    numeric = pd.to_numeric(series, errors="coerce").fillna(0.0)
    minimum = float(numeric.min())
    maximum = float(numeric.max())
    if maximum == minimum:
        return pd.Series(0.0, index=numeric.index)
    return (numeric - minimum) / (maximum - minimum)


def song_attributes(frame: pd.DataFrame) -> pd.DataFrame:
    attributes = (
        frame.groupby(["normalized_song", "normalized_artist"], as_index=False)
        .agg(
            song=("song", "first"),
            artist=("artist", "first"),
            album_type=("album_type", lambda values: values.mode().iloc[0]),
            total_tracks=("total_tracks", "median"),
            duration_minutes=("duration_minutes", "median"),
            is_explicit=("is_explicit", "first"),
        )
    )
    return attributes


def calculate_fandom_proxy(
    reentry_summary: pd.DataFrame,
    momentum: pd.DataFrame,
    frame: pd.DataFrame,
) -> pd.DataFrame:
    attributes = song_attributes(frame)
    popularity = (
        momentum[momentum["popularity_supported"]]
        .assign(popularity_sharpness=lambda value: value["popularity_change"].clip(lower=0))
        .groupby(["normalized_song", "normalized_artist"], as_index=False)
        .agg(
            popularity_sharpness=("popularity_sharpness", "mean"),
            rank_recovery_speed=("rank_recovery_speed", lambda values: max(0.0, values.mean())),
            mean_momentum_spike_score=("momentum_spike_score", "mean"),
        )
    )

    proxy = reentry_summary.merge(
        popularity,
        on=["normalized_song", "normalized_artist"],
        how="left",
    ).merge(
        attributes,
        on=["normalized_song", "normalized_artist"],
        how="left",
        suffixes=("", "_attribute"),
    )
    proxy["popularity_sharpness"] = proxy["popularity_sharpness"].fillna(0.0)
    proxy["rank_recovery_speed"] = proxy["rank_recovery_speed"].fillna(0.0)
    proxy["mean_momentum_spike_score"] = proxy["mean_momentum_spike_score"].fillna(0.0)

    proxy["reentry_frequency_normalized"] = min_max_normalize(
        proxy["reentry_count"]
    )
    proxy["popularity_sharpness_normalized"] = min_max_normalize(
        proxy["popularity_sharpness"]
    )
    proxy["rank_recovery_normalized"] = min_max_normalize(
        proxy["rank_recovery_speed"]
    )
    proxy["fandom_intensity_proxy_score"] = (
        40.0 * proxy["reentry_frequency_normalized"]
        + 30.0 * proxy["popularity_sharpness_normalized"]
        + 30.0 * proxy["rank_recovery_normalized"]
    ).round(3)

    if "song_attribute" in proxy.columns:
        proxy = proxy.drop(columns=["song_attribute"])
    proxy = proxy.sort_values(
        ["fandom_intensity_proxy_score", "reentry_count", "normalized_song"],
        ascending=[False, False, True],
    ).reset_index(drop=True)
    proxy["proxy_rank"] = proxy.index + 1
    return proxy


def content_attribute_summary(
    momentum: pd.DataFrame,
    frame: pd.DataFrame,
    reentry_only: bool = False,
) -> pd.DataFrame:
    attributes = song_attributes(frame)
    run_content = momentum.merge(
        attributes,
        on=["normalized_song", "normalized_artist"],
        how="left",
    )
    if reentry_only:
        run_content = run_content[~run_content["is_initial_entry"]].copy()

    return (
        run_content.groupby(["album_type", "is_explicit"], observed=True)
        .agg(
            runs=("momentum_spike_score", "size"),
            mean_momentum_spike_score=("momentum_spike_score", "mean"),
            median_momentum_spike_score=("momentum_spike_score", "median"),
            mean_rank_jump=("rank_jump", "mean"),
            mean_rank_recovery_speed=("rank_recovery_speed", "mean"),
            mean_post_peak_retention=("post_peak_retention_observed_days", "mean"),
        )
        .reset_index()
        .sort_values(["album_type", "is_explicit"])
    )


def album_comeback_advantage(momentum: pd.DataFrame, frame: pd.DataFrame) -> dict:
    reentry = momentum[~momentum["is_initial_entry"]].merge(
        song_attributes(frame),
        on=["normalized_song", "normalized_artist"],
        how="left",
    )
    means = reentry.groupby("album_type")["momentum_spike_score"].mean()
    album_mean = float(means.get("album", float("nan")))
    single_mean = float(means.get("single", float("nan")))
    if pd.isna(album_mean) or pd.isna(single_mean) or single_mean == 0:
        index = float("nan")
    else:
        index = 100.0 * (album_mean - single_mean) / abs(single_mean)
    return {
        "album_mean_reentry_momentum": album_mean,
        "single_mean_reentry_momentum": single_mean,
        "album_comeback_advantage_index_percent": index,
    }
