import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

# Paths
ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
# Reproducible figure settings
SEED = 2026
FIGSIZE = (7, 4.5)
DPI = 200
ALPHA = 0.05
plt.rcParams.update({
    "font.size": 10,
    "axes.labelsize": 10,
    "axes.titlesize": 11,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
})

def read_csv(filename):
    path = RESULTS / filename
    if not path.exists():
        raise FileNotFoundError(f"Required input file not found: {path}")
    with path.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_figure(fig, filename):
    path = RESULTS / filename
    fig.tight_layout()
    fig.savefig(path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {path}")

# ---------------------------------------------------------
# FIGURE 1: Power vs. number of problems
# ---------------------------------------------------------
def make_power_vs_n():
    p1, p2 = 0.50, 0.60
    z_alpha = norm.ppf(1 - ALPHA / 2)
    def analytic_power(n):
        se = np.sqrt(
            p1 * (1 - p1) / n
            + p2 * (1 - p2) / n
        )
        return norm.cdf(abs(p2 - p1) / se - z_alpha)
    def simulated_power(n, rng, trials=5000):
        x1 = rng.binomial(n, p1, trials)
        x2 = rng.binomial(n, p2, trials)
        pooled = (x1 + x2) / (2 * n)
        se = np.sqrt(2 * pooled * (1 - pooled) / n)

        z = np.divide(
            x2 / n - x1 / n,
            se,
            out=np.zeros(trials),
            where=se > 0,
        )
        return np.mean(np.abs(z) > z_alpha)
    rng = np.random.default_rng(SEED)
    ns = np.arange(10, 501)
    sim_ns = [10, 30, 60, 100, 150, 200, 250, 300, 385, 450]
    sim_values = [
        simulated_power(n, rng)
        for n in sim_ns
    ]
    fig, ax = plt.subplots(figsize=FIGSIZE)
    ax.plot(
        ns,
        [analytic_power(n) for n in ns],
        label="Analytic power",
    )
    ax.scatter(
        sim_ns,
        sim_values,
        color="black",
        zorder=3,
        label="Simulated (5,000 trials each)",
    )
    ax.axhline(
        0.80,
        linestyle="--",
        color="gray",
        linewidth=1.2,
        label="80% power",
    )
    ax.set_xlabel("Problems per arm (problems)")
    ax.set_ylabel("Power")
    ax.set_title("Naive two-arm design: 50% vs. 60% solve rates")
    ax.set_ylim(0, 1.02)
    ax.legend(loc="lower right")
    save_figure(fig, "power_vs_n.png")

# ---------------------------------------------------------
# FIGURE 2: Estimation error vs. retest length
# ---------------------------------------------------------
def make_error_vs_retest_length():
    rows = read_csv("comparison.csv")
    lengths = np.array([
        int(row["retest_length"])
        for row in rows
    ])
    fixed = np.array([
        float(row["fixed_mean_error"])
        for row in rows
    ])
    adaptive = np.array([
        float(row["adaptive_mean_error"])
        for row in rows
    ])
    # Information-limit benchmark:
    # fixed error multiplied by sqrt(0.19 / 0.25).
    information_limit = fixed * np.sqrt(0.19 / 0.25)
    fig, ax = plt.subplots(figsize=FIGSIZE)
    ax.plot(
        lengths,
        fixed,
        marker="o",
        label="Fixed difficulty",
    )
    ax.plot(
        lengths,
        adaptive,
        marker="o",
        label="Adaptive difficulty",
    )
    ax.plot(
        lengths,
        information_limit,
        linestyle="--",
        marker="",
        label="Information limit",
    )
    ax.set_xticks(lengths)
    ax.set_xlabel("Retest length (problems)")
    ax.set_ylabel("Mean absolute error (skill units)")
    ax.set_title("Adaptive vs. fixed retest measurement error")
    ax.set_ylim(bottom=0)
    ax.legend()
    save_figure(fig, "error_vs_retest_length.png")

# ---------------------------------------------------------
# FIGURE 3: False-positive rates
# ---------------------------------------------------------

def make_false_positive():
    rows = read_csv("nulltest_v2.csv")
    # Match the analysis methods used in Figure 4.
    selected_analyses = {
        "randomized_blocks": "paired_pairs",
        "interleaved": "trend_ols",
    }
    labels = []
    rates = []
    for row in rows:
        schedule = row["schedule"]
        analysis = selected_analyses.get(schedule)
        if analysis is None:
            continue
        rate = row[f"{analysis}_rate"]
        valid = int(row[f"{analysis}_valid"])
        if not rate or valid == 0:
            continue
        schedule_label = (
            "Randomized blocks"
            if schedule == "randomized_blocks"
            else "Interleaved"
        )
        labels.append(f"{schedule_label}\n{analysis}")
        rates.append(float(rate))
    if not rates:
        raise ValueError("No valid false-positive rates found in nulltest_v2.csv.")

    fig, ax = plt.subplots(figsize=FIGSIZE)
    x = np.arange(len(labels))
    bars = ax.bar(x, rates)
    ax.axhline(
        0.05,
        linestyle="--",
        color="black",
        linewidth=1.2,
        label="Nominal 5% level",
    )
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("False-positive rate")
    ax.set_title("False-positive rates for selected designs")
    ax.set_ylim(0, max(0.08, max(rates) * 1.3))
    ax.legend()
    for bar, rate in zip(bars, rates):
        ax.annotate(
            f"{rate:.1%}",
            (bar.get_x() + bar.get_width() / 2, bar.get_height()),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            fontsize=10,
        )
    save_figure(fig, "false_positive.png")


# ---------------------------------------------------------
# FIGURE 4: MDE v2 power by design
# ---------------------------------------------------------
def make_power_by_design():
    rows = read_csv("mde_v2.csv")
    # Use the analysis paired with each design for this comparison.
    selected_analyses = {
        "randomized_blocks": "paired_pairs",
        "interleaved": "trend_ols",
    }
    selected_rows = []
    for row in rows:
        schedule = row["schedule"]
        if row["analysis"] != selected_analyses.get(schedule):
            continue
        selected_rows.append(row)
    if not selected_rows:
        raise ValueError("No matching design rows found in mde_v2.csv.")
    retest_lengths = sorted({
        int(row["n_retest"])
        for row in selected_rows
    })
    block_counts = sorted({
        int(row["n_blocks"])
        for row in selected_rows
    })
    fig, axes = plt.subplots(
        1,
        len(retest_lengths),
        figsize=FIGSIZE,
        sharey=True,
    )
    if len(retest_lengths) == 1:
        axes = [axes]
    for ax, retest_length in zip(axes, retest_lengths):
        for schedule in ["randomized_blocks", "interleaved"]:
            for n_blocks in block_counts:
                group = [
                    row for row in selected_rows
                    if row["schedule"] == schedule
                    and int(row["n_blocks"]) == n_blocks
                    and int(row["n_retest"]) == retest_length
                ]
                group.sort(
                    key=lambda row: float(row["points_per_10_sessions"])
                )
                if not group:
                    continue
                x = [
                    float(row["points_per_10_sessions"])
                    for row in group
                ]
                y = [
                    float(row["power"])
                    for row in group
                ]
                schedule_label = (
                    "Randomized blocks"
                    if schedule == "randomized_blocks"
                    else "Interleaved"
                )
                ax.plot(
                    x,
                    y,
                    marker="o",
                    label=f"{schedule_label}, {n_blocks} blocks",
                )
        ax.axhline(
            0.80,
            linestyle="--",
            color="black",
            linewidth=1.2,
        )
        ax.set_title(f"{retest_length} problems/checkpoint")
        ax.set_xlabel("Effect (points per 10 sessions)")
        ax.set_ylim(0, 1.02)
        ax.grid(axis="y", alpha=0.25)
    axes[0].set_ylabel("Statistical power")
    # One shared legend for both panels.
    handles, labels = axes[-1].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="lower center",
        bbox_to_anchor=(0.5, -0.08),
        ncol=2,
        fontsize=10,
    )
    fig.suptitle("MDE v2: power by design and effect size", y=1.02)
    path = RESULTS / "power_by_design.png"
    fig.tight_layout(rect=(0, 0.18, 1, 0.95))
    fig.savefig(path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {path}")

def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    make_power_vs_n()
    make_error_vs_retest_length()
    make_false_positive()
    make_power_by_design()
    print("\nAll four figures regenerated successfully.")

if __name__ == "__main__":
    main()
