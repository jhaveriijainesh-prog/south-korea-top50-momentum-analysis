from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]


@st.cache_data
def load_dashboard_data() -> dict[str, pd.DataFrame]:
    cleaned = pd.read_csv(
        ROOT / "data" / "processed" / "south_korea_top50_cleaned.csv",
        parse_dates=["date"],
    )
    return {
        "cleaned": cleaned,
        "runs": pd.read_csv(
            ROOT / "outputs" / "tables" / "chart_runs.csv",
            parse_dates=["entry_date", "exit_date"],
        ),
        "reentries": pd.read_csv(
            ROOT / "outputs" / "tables" / "chart_reentries.csv",
            parse_dates=["entry_date", "exit_date"],
        ),
        "reentry_gaps": pd.read_csv(
            ROOT / "outputs" / "tables" / "reentry_gaps.csv",
            parse_dates=["previous_exit_date", "entry_date"],
        ),
        "song_reentry": pd.read_csv(
            ROOT / "outputs" / "tables" / "song_reentry_summary.csv",
            parse_dates=["initial_entry_date", "last_reentry_date"],
        ),
        "momentum": pd.read_csv(
            ROOT / "outputs" / "tables" / "run_momentum_kpis.csv",
            parse_dates=["entry_date", "exit_date"],
        ),
        "proxy": pd.read_csv(
            ROOT / "outputs" / "tables" / "fandom_intensity_leaderboard.csv",
            parse_dates=["initial_entry_date", "last_reentry_date"],
        ),
        "album_index": pd.read_csv(
            ROOT / "outputs" / "tables" / "album_comeback_advantage.csv"
        ),
        "entry_comparison": pd.read_csv(
            ROOT / "outputs" / "tables" / "initial_vs_reentry_momentum.csv"
        ),
        "reentry_content": pd.read_csv(
            ROOT / "outputs" / "tables" / "reentry_content_attribute_momentum.csv"
        ),
        "duration": pd.read_csv(
            ROOT / "outputs" / "tables" / "duration_rank_summary.csv"
        ),
    }


def apply_filters(
    cleaned: pd.DataFrame,
    proxy: pd.DataFrame,
    runs: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    st.sidebar.markdown("### Global filters")

    min_date = cleaned["date"].min().date()
    max_date = cleaned["date"].max().date()
    date_range = st.sidebar.date_input(
        "Date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = min_date, max_date

    artist_options = sorted(cleaned["artist"].dropna().unique())
    selected_artists = st.sidebar.multiselect(
        "Artist",
        artist_options,
        default=[],
        placeholder="All artists",
    )
    filtered_proxy = proxy.copy()
    if selected_artists:
        filtered_proxy = filtered_proxy[
            filtered_proxy["artist"].isin(selected_artists)
        ]

    song_options = sorted(filtered_proxy["song"].dropna().unique())
    selected_songs = st.sidebar.multiselect(
        "Song",
        song_options,
        default=[],
        placeholder="All songs",
    )
    if selected_songs:
        filtered_proxy = filtered_proxy[
            filtered_proxy["song"].isin(selected_songs)
        ]

    reentry_min = int(filtered_proxy["reentry_count"].min()) if not filtered_proxy.empty else 0
    reentry_max = int(filtered_proxy["reentry_count"].max()) if not filtered_proxy.empty else 0
    reentry_range = st.sidebar.slider(
        "Re-entry count",
        min_value=reentry_min,
        max_value=max(reentry_min, reentry_max),
        value=(reentry_min, max(reentry_min, reentry_max)),
    )
    filtered_proxy = filtered_proxy[
        filtered_proxy["reentry_count"].between(
            reentry_range[0], reentry_range[1]
        )
    ]

    album_types = st.sidebar.pills(
        "Album type",
        options=["All", "single", "album"],
        selection_mode="single",
        default="All",
    )
    if album_types != "All":
        filtered_proxy = filtered_proxy[
            filtered_proxy["album_type"] == album_types
        ]

    start = pd.Timestamp(start_date)
    end = pd.Timestamp(end_date)
    filtered_cleaned = cleaned[
        cleaned["date"].between(start, end)
    ].copy()
    if selected_artists:
        filtered_cleaned = filtered_cleaned[
            filtered_cleaned["artist"].isin(selected_artists)
        ]
    if selected_songs:
        filtered_cleaned = filtered_cleaned[
            filtered_cleaned["song"].isin(selected_songs)
        ]
    if album_types != "All":
        filtered_cleaned = filtered_cleaned[
            filtered_cleaned["album_type"] == album_types
        ]

    filtered_runs = runs[
        runs["entry_date"].between(start, end, inclusive="both")
    ].copy()
    if selected_songs:
        filtered_runs = filtered_runs[
            filtered_runs["song"].isin(selected_songs)
        ]
    if selected_artists:
        filtered_runs = filtered_runs[
            filtered_runs["artist"].isin(selected_artists)
        ]
    if album_types != "All":
        run_keys = filtered_proxy[
            ["normalized_song", "normalized_artist"]
        ].drop_duplicates()
        filtered_runs = filtered_runs.merge(
            run_keys,
            on=["normalized_song", "normalized_artist"],
            how="inner",
        )

    return filtered_cleaned, filtered_proxy, filtered_runs
