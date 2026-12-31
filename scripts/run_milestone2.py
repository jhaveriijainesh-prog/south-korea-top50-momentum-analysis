from pathlib import Path
import sys

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.analysis.eda import content_summary, dataset_summary, top_entities


PROCESSED = ROOT / "data" / "processed" / "south_korea_top50_cleaned.csv"
FIGURES = ROOT / "outputs" / "figures"
TABLES = ROOT / "outputs" / "tables"


def save_top_chart(frame: pd.DataFrame, column: str, title: str, filename: str) -> None:
    top = top_entities(frame, column, limit=15).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.barh(top[column], top["chart_appearances"], color="#2F80ED")
    ax.set_title(title)
    ax.set_xlabel("Chart appearances")
    ax.set_ylabel("")
    fig.tight_layout()
    fig.savefig(FIGURES / filename, dpi=180, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    frame = pd.read_csv(PROCESSED, parse_dates=["date"])
    FIGURES.mkdir(parents=True, exist_ok=True)
    TABLES.mkdir(parents=True, exist_ok=True)

    summary = dataset_summary(frame)
    pd.Series(summary, name="value").to_csv(TABLES / "milestone2_dataset_summary.csv")

    top_songs = top_entities(frame, "normalized_song", 15)
    top_artists = top_entities(frame, "normalized_artist", 15)
    top_songs.to_csv(TABLES / "top_songs_eda.csv", index=False)
    top_artists.to_csv(TABLES / "top_artists_eda.csv", index=False)
    save_top_chart(frame, "normalized_song", "Top 15 Songs by Chart Appearances", "top_songs_eda.png")
    save_top_chart(frame, "normalized_artist", "Top 15 Artists by Chart Appearances", "top_artists_eda.png")

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    axes[0].hist(frame["position"], bins=50, color="#2F80ED", edgecolor="white")
    axes[0].set_title("Playlist Rank Distribution")
    axes[0].set_xlabel("Position")
    axes[0].set_ylabel("Observations")
    axes[1].hist(frame["popularity"], bins=25, color="#27AE60", edgecolor="white")
    axes[1].set_title("Popularity Distribution")
    axes[1].set_xlabel("Popularity")
    axes[1].set_ylabel("Observations")
    fig.tight_layout()
    fig.savefig(FIGURES / "rank_popularity_distributions.png", dpi=180)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    album = frame.groupby("album_type")["position"].mean().sort_values()
    axes[0].bar(album.index, album.values, color="#9B51E0")
    axes[0].set_title("Mean Rank by Album Type")
    axes[0].set_xlabel("Album type")
    axes[0].set_ylabel("Mean rank")
    explicit = frame.groupby("is_explicit")["position"].mean().sort_index()
    axes[1].bar(["Clean", "Explicit"], explicit.values, color=["#27AE60", "#EB5757"])
    axes[1].set_title("Mean Rank by Explicit Content")
    axes[1].set_xlabel("Content")
    axes[1].set_ylabel("Mean rank")
    fig.tight_layout()
    fig.savefig(FIGURES / "content_attribute_eda.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(
        frame["duration_minutes"],
        frame["position"],
        s=8,
        alpha=0.12,
        color="#F2994A",
    )
    ax.set_title("Duration versus Playlist Position")
    ax.set_xlabel("Duration (minutes)")
    ax.set_ylabel("Position")
    fig.tight_layout()
    fig.savefig(FIGURES / "duration_rank_relationship.png", dpi=180)
    plt.close(fig)

    content = content_summary(frame)
    content.to_csv(TABLES / "content_attribute_summary.csv", index=False)

    numeric = frame[["position", "popularity", "duration_minutes", "total_tracks"]].corr()
    numeric.to_csv(TABLES / "numeric_correlations.csv")
    fig, ax = plt.subplots(figsize=(7, 5))
    image = ax.imshow(numeric, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(numeric.columns)), numeric.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(numeric.index)), numeric.index)
    for i in range(len(numeric.index)):
        for j in range(len(numeric.columns)):
            ax.text(j, i, f"{numeric.iloc[i, j]:.2f}", ha="center", va="center", color="black")
    fig.colorbar(image, ax=ax, label="Correlation")
    ax.set_title("Numeric Feature Correlations")
    fig.tight_layout()
    fig.savefig(FIGURES / "numeric_correlations.png", dpi=180)
    plt.close(fig)

    print(summary)


if __name__ == "__main__":
    main()
