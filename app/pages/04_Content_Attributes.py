import plotly.express as px
import streamlit as st

from utils.data import apply_filters, load_dashboard_data


st.set_page_config(page_title="Content Attributes", layout="wide")
st.title("Content Attribute Analysis")

data = load_dashboard_data()
cleaned, _, _ = apply_filters(
    data["cleaned"], data["proxy"], data["runs"]
)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Rank by album type")
    if cleaned.empty:
        st.info("No observations match the filters.")
    else:
        summary = (
            cleaned.groupby("album_type", as_index=False)
            .agg(mean_rank=("position", "mean"), rows=("position", "size"))
        )
        fig = px.bar(
            summary,
            x="album_type",
            y="mean_rank",
            color="album_type",
            hover_data=["rows"],
            title="Mean rank by album type",
        )
        st.plotly_chart(fig, use_container_width=True)
with col2:
    st.subheader("Rank by explicit content")
    if cleaned.empty:
        st.info("No observations match the filters.")
    else:
        cleaned["content"] = cleaned["is_explicit"].map(
            {True: "Explicit", False: "Clean"}
        )
        summary = (
            cleaned.groupby("content", as_index=False)
            .agg(mean_rank=("position", "mean"), rows=("position", "size"))
        )
        fig = px.bar(
            summary,
            x="content",
            y="mean_rank",
            color="content",
            hover_data=["rows"],
            title="Mean rank by explicit content",
        )
        st.plotly_chart(fig, use_container_width=True)

st.subheader("Duration and rank relationship")
if cleaned.empty:
    st.info("No observations match the filters.")
else:
    sample = cleaned.sample(min(len(cleaned), 5000), random_state=42)
    fig = px.scatter(
        sample,
        x="duration_minutes",
        y="position",
        color="album_type",
        opacity=0.25,
        title="Duration versus playlist position",
    )
    st.plotly_chart(fig, use_container_width=True)
