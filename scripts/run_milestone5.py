from pathlib import Path
import sys

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.analysis.proxy import (
    album_comeback_advantage,
    calculate_fandom_proxy,
    content_attribute_summary,
)


PROCESSED = ROOT / "data" / "processed" / "south_korea_top50_cleaned.csv"
REENTRY = ROOT / "outputs" / "tables" / "song_reentry_summary.csv"
MOMENTUM = ROOT / "outputs" / "tables" / "run_momentum_kpis.csv"
FIGURES = ROOT / "outputs" / "figures"
TABLES = ROOT / "outputs" / "tables"


def main() -> None:
    frame = pd.read_csv(PROCESSED, parse_dates=["date"])
    reentry = pd.read_csv(REENTRY, parse_dates=["initial_entry_date", "last_reentry_date"])
    momentum = pd.read_csv(MOMENTUM)

    proxy = calculate_fandom_proxy(reentry, momentum, frame)
    content = content_attribute_summary(momentum, frame, reentry_only=False)
    reentry_content = content_attribute_summary(momentum, frame, reentry_only=True)
    album_index = album_comeback_advantage(momentum, frame)

    FIGURES.mkdir(parents=True, exist_ok=True)
    TABLES.mkdir(parents=True, exist_ok=True)
    proxy.to_csv(
        TABLES / "fandom_intensity_leaderboard.csv",
        index=False,
        date_format="%Y-%m-%d",
    )
    content.to_csv(TABLES / "content_attribute_momentum.csv", index=False)
    reentry_content.to_csv(
        TABLES / "reentry_content_attribute_momentum.csv", index=False
    )
    pd.DataFrame([album_index]).to_csv(
        TABLES / "album_comeback_advantage.csv", index=False
    )

    top = proxy.head(15).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.barh(top["song"], top["fandom_intensity_proxy_score"], color="#27AE60")
    ax.set_title("Fandom Intensity Proxy Leaderboard")
    ax.set_xlabel("Proxy score (0-100)")
    ax.set_ylabel("")
    fig.tight_layout()
    fig.savefig(FIGURES / "fandom_intensity_leaderboard.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    content.plot(
        x="album_type",
        y="mean_momentum_spike_score",
        kind="bar",
        ax=ax,
        color="#9B51E0",
        legend=False,
    )
    ax.set_title("Mean Momentum Spike Score by Album Type")
    ax.set_xlabel("Album type")
    ax.set_ylabel("Mean momentum spike score")
    fig.tight_layout()
    fig.savefig(FIGURES / "album_momentum_comparison.png", dpi=180)
    plt.close(fig)

    duration = (
        frame.assign(
            duration_band=pd.cut(
                frame["duration_minutes"],
                bins=[0, 2.5, 3.5, 5.0, float("inf")],
                labels=["<2.5", "2.5-3.5", "3.5-5.0", ">=5.0"],
            )
        )
        .groupby("duration_band", observed=True)["position"]
        .mean()
        .reset_index()
    )
    duration.to_csv(TABLES / "duration_rank_summary.csv", index=False)

    explicit = content.groupby("is_explicit", as_index=False).agg(
        mean_momentum_spike_score=("mean_momentum_spike_score", "mean"),
        mean_rank_jump=("mean_rank_jump", "mean"),
    )
    explicit.to_csv(TABLES / "explicit_momentum_summary.csv", index=False)

    print(
        {
            "proxy_songs": len(proxy),
            "top_proxy_song": proxy.iloc[0]["song"],
            "top_proxy_score": proxy.iloc[0]["fandom_intensity_proxy_score"],
            "album_comeback_advantage": album_index,
        }
    )


if __name__ == "__main__":
    main()
