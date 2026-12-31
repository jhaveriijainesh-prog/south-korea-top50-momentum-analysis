import plotly.express as px
import streamlit as st

from utils.data import apply_filters, load_dashboard_data


st.set_page_config(page_title="Fandom Intensity", layout="wide")
st.title("Fandom Intensity Proxy")
st.caption(
    "Estimated chart-based engagement proxy; not a direct measure of fans or fandom activity."
)

data = load_dashboard_data()
_, proxy, _ = apply_filters(
    data["cleaned"], data["proxy"], data["runs"]
)

col1, col2, col3 = st.columns(3)
col1.metric("Leaderboard songs", f"{len(proxy):,}")
col2.metric(
    "Top proxy score",
    f"{proxy['fandom_intensity_proxy_score'].max():.1f}"
    if not proxy.empty
    else "N/A",
)
album_index = float(
    data["album_index"]["album_comeback_advantage_index_percent"].iloc[0]
)
col3.metric("Album comeback advantage", f"{album_index:+.1f}%")

if proxy.empty:
    st.info("No songs match the current filters.")
else:
    top = proxy.sort_values(
        "fandom_intensity_proxy_score", ascending=False
    ).head(20)
    fig = px.bar(
        top,
        x="fandom_intensity_proxy_score",
        y="song",
        orientation="h",
        hover_data=[
            "reentry_count",
            "popularity_sharpness",
            "rank_recovery_speed",
        ],
        title="Fandom Intensity Proxy Leaderboard",
    )
    fig.update_layout(yaxis={"categoryorder": "total ascending"}, height=520)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Proxy table")
    st.dataframe(
        top[
            [
                "proxy_rank",
                "song",
                "artist",
                "reentry_count",
                "popularity_sharpness",
                "rank_recovery_speed",
                "fandom_intensity_proxy_score",
            ]
        ],
        use_container_width=True,
        hide_index=True,
    )
