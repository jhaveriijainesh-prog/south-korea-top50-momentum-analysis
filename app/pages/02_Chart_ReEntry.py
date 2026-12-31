import plotly.express as px
import streamlit as st

from utils.data import apply_filters, load_dashboard_data


st.set_page_config(page_title="Chart Re-Entry", layout="wide")
st.title("Chart Re-Entry Analysis")

data = load_dashboard_data()
cleaned, proxy, runs = apply_filters(
    data["cleaned"], data["proxy"], data["runs"]
)

col1, col2, col3 = st.columns(3)
col1.metric("Filtered chart runs", f"{len(runs):,}")
col2.metric(
    "Detected re-entries",
    f"{int((runs['is_initial_entry'] == False).sum()) if not runs.empty else 0:,}",
)
col3.metric(
    "Median re-entry gap",
    f"{data['reentry_gaps']['gap_days'].median():.0f} days",
)

st.subheader("Re-entry timeline")
if proxy.empty:
    st.info("No songs match the current filters.")
else:
    timeline = proxy.sort_values("reentry_count", ascending=False).head(20)
    fig = px.timeline(
        timeline,
        x_start="initial_entry_date",
        x_end="last_reentry_date",
        y="song",
        color="artist",
        hover_data=["reentry_count", "best_peak_position"],
        title="Initial entry to latest re-entry",
    )
    fig.update_layout(height=520)
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Re-entry frequency")
    top = proxy.sort_values("reentry_count", ascending=False).head(15)
    if top.empty:
        st.info("No re-entry records.")
    else:
        fig = px.bar(
            top,
            x="reentry_count",
            y="song",
            orientation="h",
            title="Top re-entry songs",
        )
        fig.update_layout(yaxis={"categoryorder": "total ascending"}, height=430)
        st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Re-entry gap distribution")
    gaps = data["reentry_gaps"]
    fig = px.histogram(
        gaps,
        x="gap_days",
        nbins=30,
        title="Days from prior observed exit",
    )
    fig.update_layout(height=430)
    st.plotly_chart(fig, use_container_width=True)
