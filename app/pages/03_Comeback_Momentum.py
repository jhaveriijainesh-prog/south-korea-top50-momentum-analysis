import plotly.express as px
import streamlit as st

from utils.data import apply_filters, load_dashboard_data


st.set_page_config(page_title="Comeback Momentum", layout="wide")
st.title("Comeback Momentum")

data = load_dashboard_data()
_, proxy, runs = apply_filters(
    data["cleaned"], data["proxy"], data["runs"]
)
momentum = data["momentum"]
if not proxy.empty:
    momentum = momentum[
        momentum["normalized_song"].isin(proxy["normalized_song"])
    ]

col1, col2, col3 = st.columns(3)
col1.metric("Momentum runs", f"{len(momentum):,}")
col2.metric(
    "Mean momentum score",
    f"{momentum['momentum_spike_score'].mean():.1f}"
    if not momentum.empty
    else "N/A",
)
col3.metric(
    "Popularity-supported runs",
    f"{int(momentum['popularity_supported'].sum())}"
    if not momentum.empty
    else "0",
)

left, right = st.columns(2)
with left:
    st.subheader("Momentum leaders")
    top = momentum.sort_values("momentum_spike_score", ascending=False).head(15)
    if top.empty:
        st.info("No momentum runs match the filters.")
    else:
        fig = px.bar(
            top,
            x="momentum_spike_score",
            y="song",
            orientation="h",
            color="is_initial_entry",
            hover_data=["rank_jump", "rank_recovery_days", "popularity_change"],
            title="Top run-level momentum",
        )
        fig.update_layout(yaxis={"categoryorder": "total ascending"}, height=470)
        st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Initial entry versus re-entry")
    comparison = data["entry_comparison"].copy()
    comparison["entry_type"] = comparison["is_initial_entry"].map(
        {True: "Initial entry", False: "Re-entry"}
    )
    fig = px.bar(
        comparison,
        x="entry_type",
        y=["mean_rank_jump", "mean_post_peak_retention"],
        barmode="group",
        title="Mean rank jump and retention",
    )
    fig.update_layout(height=470)
    st.plotly_chart(fig, use_container_width=True)
