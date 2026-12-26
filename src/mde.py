
import argparse
import csv
import time
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
try:
    from . import experiment, analyze, learner
except ImportError:
    import experiment
    import analyze
    import learner

SEED = 2026
SCHEDULES = [
    "blocked",
    "randomized_blocks",
    "interleaved",
]
FULL_BLOCK_COUNTS = [4, 6, 8, 12]
FULL_DELTAS = [0.02, 0.05, 0.10, 0.20, 0.30, 0.50]
REDUCED_BLOCK_COUNTS = [6, 12]
REDUCED_DELTAS = [0.02, 0.10, 0.30, 0.50]
EXTENSION_DELTAS = [0.70, 0.80, 0.90, 1.00]
BLOCK_LEN = 3
N_RETEST = 20
MODE = "adaptive"
ALPHA = 0.05
RESULTS_DIR = Path("results")
CSV_PATH = RESULTS_DIR / "mde_sweep1.csv"
PLOT_PATH = RESULTS_DIR / "mde_sweep1.png"
MDE_PATH = RESULTS_DIR / "mde_sweep1_mde80.txt"
CSV_FIELDS = [
    "schedule",
    "n_blocks",
    "delta",
    "power",
    "total_problems",
    "days",
    "valid_sims",
    "invalid_sims",
]

def simulate_cell(schedule, n_blocks, delta, sims, params):
   # Independent, reproducible random stream for each cell.
    schedule_index = SCHEDULES.index(schedule)
    delta_key = int(round(delta * 1000))
    rng = np.random.default_rng(
        np.random.SeedSequence(
            [SEED, schedule_index, n_blocks, delta_key]
        )
    )
    detections = 0
    valid_sims = 0
    invalid_sims = 0
    for _ in range(sims):
        try:
            result = experiment.run_experiment(
                kind=schedule,
                n_blocks=n_blocks,
                block_len=BLOCK_LEN,
                delta=delta,
                n_retest=N_RETEST,
                mode=MODE,
                params=params,
                rng=rng,
            )
            effect, standard_error, p_value = analyze.trend_ols(
                result["d_hat"],
                result["nA"],
                result["j_index"],
            )
            if not (
                np.isfinite(effect)
                and np.isfinite(standard_error)
                and np.isfinite(p_value)
            ):
                invalid_sims += 1
                continue
            valid_sims += 1
            if p_value < ALPHA and effect > 0:
                detections += 1
        except (ValueError, np.linalg.LinAlgError, FloatingPointError):
            invalid_sims += 1
    power = (
        detections / valid_sims
        if valid_sims > 0
        else float("nan")
    )
    return {
        "schedule": schedule,
        "n_blocks": n_blocks,
        "delta": delta,
        "power": power,
        "total_problems": N_RETEST * (n_blocks + 1),
        "days": n_blocks * BLOCK_LEN,
        "valid_sims": valid_sims,
        "invalid_sims": invalid_sims,
    }

def save_csv(rows):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for row in sorted(
            rows,
            key=lambda r: (
                r["schedule"],
                r["n_blocks"],
                r["delta"],
            ),
        ):
            writer.writerow(row)

def interpolate_mde(points):
    points = sorted(points, key=lambda x: x[0])
    points = [
        (delta, power)
        for delta, power in points
        if np.isfinite(power)
    ]
    if not points:
        return "not estimable (no valid fits)"
    if points[0][1] >= 0.80:
        return f"<= {points[0][0]:.3f}"
    for i in range(1, len(points)):
        x0, y0 = points[i - 1]
        x1, y1 = points[i]
        if y1 >= 0.80 and y0 < 0.80:
            if y1 == y0:
                return f"{x1:.3f}"
            estimate = x0 + (0.80 - y0) * (x1 - x0) / (y1 - y0)
            return f"{estimate:.3f}"
    return None

def calculate_all_mdes(rows, block_counts, schedules=SCHEDULES):
    results = {}
    for schedule in schedules:
        for n_blocks in block_counts:
            points = [
                (row["delta"], row["power"])
                for row in rows
                if row["schedule"] == schedule
                and row["n_blocks"] == n_blocks
            ]
            results[(schedule, n_blocks)] = interpolate_mde(points)
    return results

def save_mde_report(rows, block_counts, schedules=SCHEDULES):
    mdes = calculate_all_mdes(rows, block_counts, schedules)
    lines = [
        "SWEEP 1: MINIMUM DETECTABLE EFFECT AT 80% POWER",
        f"Seed: {SEED}",
        f"Re-test problems per checkpoint: {N_RETEST}",
        f"Block length: {BLOCK_LEN}",
        f"Mode: {MODE}",
        "",
    ]
    for schedule in schedules:
        for n_blocks in block_counts:
            key = (schedule, n_blocks)
            estimate = mdes[key]
            if estimate is None:
                estimate = "above 1.00"
            lines.append(
                f"{schedule}, {n_blocks} blocks: MDE80 = {estimate}"
            )
    report = "\n".join(lines)
    MDE_PATH.write_text(report + "\n", encoding="utf-8")
    print("\n" + report)
    print(f"\nMDE report saved to: {MDE_PATH}")

def make_plot(rows, block_counts, schedules=SCHEDULES):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(
        2,
        2,
        figsize=(12, 9),
        sharex=True,
        sharey=True,
    )
    axes = axes.flatten()
    for ax, n_blocks in zip(axes, block_counts):
        for schedule in schedules:
            points = sorted(
                [
                    (row["delta"], row["power"])
                    for row in rows
                    if row["schedule"] == schedule
                    and row["n_blocks"] == n_blocks
                    and np.isfinite(row["power"])
                ],
                key=lambda x: x[0],
            )
            if points:
                x_values = [p[0] for p in points]
                y_values = [p[1] for p in points]
                ax.plot(
                    x_values,
                    y_values,
                    marker="o",
                    label=schedule,
                )
        ax.axhline(
            0.80,
            linestyle="--",
            linewidth=1,
            label="80% power",
        )
        ax.set_title(f"{n_blocks} blocks ({n_blocks * BLOCK_LEN} days)")
        ax.set_xlabel("True effect (delta)")
        ax.set_ylabel("Power")
        ax.set_ylim(0, 1.05)
        ax.grid(True, alpha=0.3)
        ax.legend()
    fig.suptitle("Sweep 1: Power vs. True Effect Size")
    fig.tight_layout()
    fig.savefig(PLOT_PATH, dpi=200)
    plt.close(fig)
    print(f"Plot saved to: {PLOT_PATH}")

def main():
    parser = argparse.ArgumentParser(
        description="Sweep 1: estimate minimum detectable effects."
    )
    parser.add_argument(
        "--sims",
        type=int,
        default=300,
        help="Learner simulations per grid cell (default: 300).",
    )
    parser.add_argument(
        "--reduced-grid",
        action="store_true",
        help="Use 6 and 12 blocks and four initial delta values.",
    )
    parser.add_argument(
        "--forget",
        type=float,
        default=0.05,
        help="Learner forgetting rate.",
    )
    parser.add_argument(
        "--carry",
        type=float,
        default=0.3,
        help="Learner carryover coefficient.",
    )
    parser.add_argument(
        "--lam",
        type=float,
        default=0.05,
        help="Learning-curve decay rate.",
    )
    parser.add_argument(
        "--schedule",
        choices=SCHEDULES,
        default=None,
        help="Run only one schedule; default is all schedules.",
    )
    args = parser.parse_args()
    active_schedules = ([args.schedule] if args.schedule else SCHEDULES)
    if args.sims <= 0:
        parser.error("--sims must be positive.")
    if args.reduced_grid:
        block_counts = REDUCED_BLOCK_COUNTS
        deltas = REDUCED_DELTAS
    else:
        block_counts = FULL_BLOCK_COUNTS
        deltas = FULL_DELTAS
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    params = learner.LearnerParams(
        forget=args.forget,
        carry=args.carry,
        lam=args.lam,
    )
    rows = []
    initial_cells = (len(active_schedules) * len(block_counts) * len(deltas))
    total_initial_sims = initial_cells * args.sims
    print("SWEEP 1")
    print(f"Seed: {SEED}")
    print(f"Simulations per cell: {args.sims}")
    print(f"Schedules: {active_schedules}")
    print(f"Block counts: {block_counts}")
    print(f"Initial deltas: {deltas}")
    print(f"Initial grid cells: {initial_cells}")
    print(f"Initial learner simulations: {total_initial_sims}")
    print()
    start_time = time.perf_counter()
    completed = 0
    # Stage 1: requested initial grid.
    for schedule in active_schedules:
        for n_blocks in block_counts:
            for delta in deltas:
                cell_start = time.perf_counter()
                row = simulate_cell(
                    schedule,
                    n_blocks,
                    delta,
                    args.sims,
                    params,
                )
                rows.append(row)
                completed += 1
                elapsed = time.perf_counter() - cell_start
                power_text = (
                    f"{row['power']:.3f}"
                    if np.isfinite(row["power"])
                    else "N/A"
                )
                print(
                    f"[{completed}/{initial_cells}] "
                    f"{schedule}, blocks={n_blocks}, "
                    f"delta={delta:.2f}, power={power_text}, "
                    f"valid={row['valid_sims']}, "
                    f"invalid={row['invalid_sims']}, "
                    f"cell_time={elapsed:.1f}s"
                )
                # Checkpoint after every cell.
                save_csv(rows)
    initial_elapsed = time.perf_counter() - start_time
    projected_full_seconds = (
        initial_elapsed * (300 / args.sims)
        if args.sims != 300
        else initial_elapsed
    )
    print("\nINITIAL GRID COMPLETE")
    print(f"Elapsed: {initial_elapsed / 60:.1f} minutes")
    print(
        "Projected 300-simulation runtime for this grid: "
        f"{projected_full_seconds / 60:.1f} minutes"
    )
    if not args.reduced_grid and args.sims == 50:
        if projected_full_seconds > 90 * 60:
            print(
                "WARNING: projected full-grid runtime exceeds "
                "90 minutes. Use --reduced-grid for the real sweep."
            )
        else:
            print(
                "Projected runtime is within 90 minutes. "
                "The full grid is feasible."
            )
    # Stage 2: extend only schedule/block-count combinations that have not reached 80% power at their largest initial delta.
    needs_extension = []
    for schedule in active_schedules:
        for n_blocks in block_counts:
            points = [
                (row["delta"], row["power"])
                for row in rows
                if row["schedule"] == schedule
                and row["n_blocks"] == n_blocks
                and np.isfinite(row["power"])
            ]
            reached = any(power >= 0.80 for _, power in points)
            if not reached:
                needs_extension.append((schedule, n_blocks))
    if needs_extension:
        print("\nEXTENDING CELLS THAT DID NOT REACH 80% POWER")
        print(needs_extension)
        for schedule, n_blocks in needs_extension:
            for delta in EXTENSION_DELTAS:
                row = simulate_cell(
                    schedule,
                    n_blocks,
                    delta,
                    args.sims,
                    params,
                )
                rows.append(row)
                power_text = (
                    f"{row['power']:.3f}"
                    if np.isfinite(row["power"])
                    else "N/A"
                )
                print(
                    f"Extension: {schedule}, blocks={n_blocks}, "
                    f"delta={delta:.2f}, power={power_text}, "
                    f"valid={row['valid_sims']}"
                )
                save_csv(rows)
    # Final outputs.
    save_csv(rows)
    make_plot(rows, block_counts, active_schedules)
    save_mde_report(rows, block_counts, active_schedules)
    total_elapsed = time.perf_counter() - start_time
    print("\nSWEEP COMPLETE")
    print(f"CSV: {CSV_PATH}")
    print(f"Plot: {PLOT_PATH}")
    print(f"MDE report: {MDE_PATH}")
    print(f"Total runtime: {total_elapsed / 60:.1f} minutes")
    print(f"Total grid rows: {len(rows)}")

if __name__ == "__main__":
    main()
