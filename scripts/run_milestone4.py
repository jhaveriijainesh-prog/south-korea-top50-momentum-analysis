from pathlib import Path
import sys

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.analysis.momentum import calculate_momentum, compare_entry_types


PROCESSED = ROOT / "data" / "processed" / "south_korea_top50_cleaned.csv"
RUNS = ROOT / "outputs" / "tables" / "chart_runs.csv"
FIGURES = ROOT / "outputs" / "figures"
TABLES = ROOT / "outputs" / "tables"


def main() -> None:
    frame = pd.read_csv(PROCESSED, parse_dates=["date"])
    runs = pd.read_csv(RUNS, parse_dates=["entry_date", "exit_date"])
    momentum = calculate_momentum(frame, runs)
    comparison = compare_entry_types(momentum)

    TABLES.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)
    momentum.to_csv(
        TABLES / "run_momentum_kpis.csv", index=False, date_format="%Y-%m-%d"
    )
    comparison.to_csv(TABLES / "initial_vs_reentry_momentum.csv", index=False)

    top = momentum.sort_values("momentum_spike_score", ascending=False).head(15).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.barh(top["song"], top["momentum_spike_score"], color="#F2994A")
    ax.set_title("Top 15 Run-Level Momentum Spike Scores")
    ax.set_xlabel("Momentum Spike Score (0-100)")
    ax.set_ylabel("")
    fig.tight_layout()
    fig.savefig(FIGURES / "top_momentum_spikes.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    labels = comparison["is_initial_entry"].map(
        {True: "Initial entry", False: "Re-entry"}
    )
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    axes[0].bar(labels, comparison["mean_rank_jump"], color=["#2F80ED", "#9B51E0"])
    axes[0].set_title("Mean Rank Jump")
    axes[0].set_ylabel("Entry rank minus peak rank")
    axes[1].bar(
        labels,
        comparison["mean_post_peak_retention"],
        color=["#2F80ED", "#9B51E0"],
    )
    axes[1].set_title("Mean Post-Peak Retention")
    axes[1].set_ylabel("Observed days")
    fig.tight_layout()
    fig.savefig(FIGURES / "initial_vs_reentry_momentum.png", dpi=180)
    plt.close(fig)

    print(
        {
            "momentum_runs": len(momentum),
            "initial_runs": int(momentum["is_initial_entry"].sum()),
            "reentry_runs": int((~momentum["is_initial_entry"]).sum()),
            "popularity_supported_runs": int(
                momentum["popularity_supported"].sum()
            ),
        }
    )
    print(comparison.to_string(index=False))


if __name__ == "__main__":
    main()
