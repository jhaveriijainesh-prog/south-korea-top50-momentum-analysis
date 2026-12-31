import streamlit as st

from utils.data import apply_filters, load_dashboard_data


st.set_page_config(page_title="Data Quality and Methodology", layout="wide")
st.title("Data Quality and Methodology")

data = load_dashboard_data()
cleaned, _, _ = apply_filters(
    data["cleaned"], data["proxy"], data["runs"]
)

st.warning(
    "The supplied CSV is synthetic. Results describe simulated chart records and must not be presented as verified real-world K-pop market behavior.",
)

col1, col2, col3 = st.columns(3)
col1.metric("Cleaned rows", f"{len(cleaned):,}")
col2.metric("Observed snapshots", f"{cleaned['date'].nunique():,}")
col3.metric("Unique songs", f"{cleaned['normalized_song'].nunique():,}")

st.subheader("Data quality summary")
quality_rows = [
    ("Raw rows", "27,800"),
    ("Cleaned rows", "27,750"),
    ("Exact duplicate rows removed", "16"),
    ("Chart-key duplicate rows removed", "34"),
    ("Missing calendar dates", "2025-03-14; 2025-03-25; 2025-07-11; 2025-08-13"),
]
st.table(
    {
        "Metric": [row[0] for row in quality_rows],
        "Value": [row[1] for row in quality_rows],
    }
)

st.subheader("KPI formulas")
st.markdown(
    """
- **Re-entry frequency:** count of observed chart runs after the initial run.
- **Rank jump:** entry rank minus peak rank; larger positive values indicate stronger rank recovery.
- **Rank recovery speed:** rank jump divided by calendar days to first peak.
- **Post-comeback retention:** observed chart rows in the run; missing calendar dates remain gaps.
- **Momentum Spike Score:** `70% × rank-jump score + 30% × supported positive popularity change`.
- **Album Comeback Advantage Index:** percent difference between album and single mean re-entry momentum.
- **Fandom Intensity Proxy:** `40% re-entry frequency + 30% popularity sharpness + 30% rank recovery`, with min-max normalization.
"""
)

st.subheader("Methodological limitations")
st.markdown(
    """
- Missing snapshot dates are not inferred or backfilled.
- An observed absence is treated as an exit even though the dataset may not distinguish a genuine market exit from an unavailable snapshot.
- Popularity is static or insufficient for 805 momentum runs.
- Re-entry counts and retention describe synthetic observations, not fans or continuous real-world chart presence.
- Content comparisons are descriptive and unadjusted.
- The album-explicit re-entry group is small and should not be generalized.
"""
)
