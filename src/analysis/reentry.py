import pandas as pd


def detect_chart_runs(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    observed_dates = sorted(frame["date"].drop_duplicates())
    key_columns = ["normalized_song", "normalized_artist"]

    run_rows = []
    reentry_rows = []

    for key, group in frame.groupby(key_columns, dropna=False, sort=True):
        normalized_song, normalized_artist = key
        display_song = group["song"].dropna().astype(str).iloc[0]
        display_artist = group["artist"].dropna().astype(str).iloc[0]
        presence = set(group["date"])
        active = False
        run_start = None
        run_positions = []
        run_rows_for_song = []

        for snapshot_date in observed_dates:
            if snapshot_date not in presence:
                if active:
                    run_end = run_positions[-1]["date"]
                    run_row = {
                        "normalized_song": normalized_song,
                        "normalized_artist": normalized_artist,
                        "song": display_song,
                        "artist": display_artist,
                        "run_number": len(run_rows_for_song) + 1,
                        "entry_date": run_start,
                        "exit_date": run_end,
                        "retention_observed_days": len(run_positions),
                        "peak_position": min(item["position"] for item in run_positions),
                        "is_initial_entry": len(run_rows_for_song) == 0,
                    }
                    run_rows_for_song.append(run_row)
                    active = False
                    run_positions = []
                continue

            if not active:
                active = True
                run_start = snapshot_date
            run_positions.append(
                {
                    "date": snapshot_date,
                    "position": int(
                        group.loc[group["date"] == snapshot_date, "position"].iloc[0]
                    ),
                }
            )

        if active:
            run_row = {
                "normalized_song": normalized_song,
                "normalized_artist": normalized_artist,
                "song": display_song,
                "artist": display_artist,
                "run_number": len(run_rows_for_song) + 1,
                "entry_date": run_start,
                "exit_date": pd.NaT,
                "retention_observed_days": len(run_positions),
                "peak_position": min(item["position"] for item in run_positions),
                "is_initial_entry": len(run_rows_for_song) == 0,
            }
            run_rows_for_song.append(run_row)

        run_rows.extend(run_rows_for_song)
        for run in run_rows_for_song:
            if not run["is_initial_entry"]:
                reentry_rows.append(run)

    runs = pd.DataFrame(run_rows)
    reentries = pd.DataFrame(reentry_rows)
    if not runs.empty:
        runs["entry_date"] = pd.to_datetime(runs["entry_date"])
        runs["exit_date"] = pd.to_datetime(runs["exit_date"])
    if not reentries.empty:
        reentries["entry_date"] = pd.to_datetime(reentries["entry_date"])
        reentries["exit_date"] = pd.to_datetime(reentries["exit_date"])
    return runs, reentries


def summarize_reentries(runs: pd.DataFrame) -> pd.DataFrame:
    if runs.empty:
        return pd.DataFrame(
            columns=[
                "normalized_song",
                "normalized_artist",
                "song",
                "artist",
                "initial_entry_date",
                "reentry_count",
                "total_chart_appearances",
                "distinct_observed_runs",
                "first_peak_position",
                "best_peak_position",
                "last_reentry_date",
            ]
        )

    summary = (
        runs.groupby(
            ["normalized_song", "normalized_artist"],
            as_index=False,
            dropna=False,
        )
        .agg(
            song=("song", "first"),
            artist=("artist", "first"),
            initial_entry_date=("entry_date", "min"),
            reentry_count=("is_initial_entry", lambda values: int((~values).sum())),
            total_chart_appearances=("retention_observed_days", "sum"),
            distinct_observed_runs=("run_number", "max"),
            first_peak_position=("peak_position", "first"),
            best_peak_position=("peak_position", "min"),
            last_reentry_date=(
                "entry_date",
                lambda values: values.iloc[-1] if len(values) > 1 else pd.NaT,
            ),
        )
        .sort_values(
            ["reentry_count", "total_chart_appearances", "normalized_song"],
            ascending=[False, False, True],
        )
        .reset_index(drop=True)
    )
    return summary
