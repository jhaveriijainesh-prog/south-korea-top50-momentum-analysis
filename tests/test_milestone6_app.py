import pandas as pd
from pathlib import Path
from streamlit.testing.v1 import AppTest


def filter_sample(frame, start, end, artists=None, songs=None, album_type="All"):
    result = frame[
        frame["date"].between(pd.Timestamp(start), pd.Timestamp(end))
    ].copy()
    if artists:
        result = result[result["artist"].isin(artists)]
    if songs:
        result = result[result["song"].isin(songs)]
    if album_type != "All":
        result = result[result["album_type"] == album_type]
    return result


def test_dashboard_date_filter():
    frame = pd.DataFrame(
        {
            "date": pd.to_datetime(["2025-01-01", "2025-01-03"]),
            "artist": ["A", "B"],
            "song": ["Song A", "Song B"],
            "album_type": ["single", "album"],
        }
    )
    result = filter_sample(frame, "2025-01-02", "2025-01-04")
    assert len(result) == 1
    assert result.iloc[0]["artist"] == "B"


def test_dashboard_artist_song_and_album_filters():
    frame = pd.DataFrame(
        {
            "date": pd.to_datetime(["2025-01-01"] * 3),
            "artist": ["A", "A", "B"],
            "song": ["Song A", "Song A", "Song B"],
            "album_type": ["single", "album", "album"],
        }
    )
    result = filter_sample(
        frame,
        "2025-01-01",
        "2025-01-01",
        artists=["A"],
        songs=["Song A"],
        album_type="album",
    )
    assert len(result) == 1


def test_dashboard_empty_filter():
    frame = pd.DataFrame(
        {
            "date": pd.to_datetime(["2025-01-01"]),
            "artist": ["A"],
            "song": ["Song A"],
            "album_type": ["single"],
        }
    )
    result = filter_sample(
        frame,
        "2025-02-01",
        "2025-02-28",
    )
    assert result.empty


def test_streamlit_home_renders():
    app_path = Path(__file__).resolve().parents[1] / "app" / "Home.py"
    app = AppTest.from_file(app_path, default_timeout=10)
    app.run()
    assert not app.exception
