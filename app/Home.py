import pandas as pd
import plotly.express as px
import streamlit as st

from utils.data import apply_filters, load_dashboard_data


st.set_page_config(
    page_title="South Korea Top 50 Momentum",
    page_icon="KR",
    layout="wide",
)

st.markdown(
    """
    <style>
    .block-container {padding-top: 2rem; padding-bottom: 2rem;}
    [data-testid="stMetric"] {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 16px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

data = load_dashboard_data()
cleaned, proxy, runs = apply_filters(
    data["cleaned"], data["proxy"], data["runs"]
)

st.title("South Korea Top 50: Comeback Momentum")
st.caption(
    "Synthetic-data analytics for chart re-entry, momentum and estimated fandom intensity"
)

st.warning(
    "Synthetic dataset notice: findings describe simulated records only and do not represent verified real-world K-pop behavior or actual fandom activity.",
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Snapshot observations", f"{len(cleaned):,}")
col2.metric("Observed dates", f"{cleaned['date'].nunique():,}")
col3.metric(
    "Songs with re-entries",
    f"{int((proxy['reentry_count'] > 0).sum()) if not proxy.empty else 0:,}",
)
col4.metric(
    "Top proxy score",
    f"{proxy['fandom_intensity_proxy_score'].max():.1f}"
    if not proxy.empty
    else "N/A",
)

left, right = st.columns([1.25, 1])
with left:
    st.subheader("Snapshot coverage")
    coverage = cleaned.groupby("date").size().reset_index(name="entries")
    if coverage.empty:
        st.info("No observations match the current filters.")
    else:
        fig = px.line(
            coverage,
            x="date",
            y="entries",
            markers=True,
            title="Daily Top 50 entries",
        )
        fig.update_layout(height=340)
        st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Album mix")
    if cleaned.empty:
        st.info("No observations match the current filters.")
    else:
        mix = cleaned["album_type"].value_counts().reset_index()
        mix.columns = ["album_type", "count"]
        fig = px.pie(
            mix,
            names="album_type",
            values="count",
            hole=0.55,
            title="Observed content mix",
        )
        fig.update_layout(height=340)
        st.plotly_chart(fig, use_container_width=True)

st.subheader("Top re-entry songs")
if proxy.empty:
    st.info("No re-entry songs match the current filters.")
else:
    top = proxy.sort_values(
        ["reentry_count", "total_chart_appearances"], ascending=False
    ).head(12)
    fig = px.bar(
        top,
        x="reentry_count",
        y="song",
        orientation="h",
        hover_data=["artist", "total_chart_appearances"],
        title="Most detected re-entries",
    )
    fig.update_layout(height=430, yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)
