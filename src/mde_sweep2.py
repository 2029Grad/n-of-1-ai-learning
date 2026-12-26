
import argparse
import csv
import time
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
try:
    from . import analyze, experiment, learner
except ImportError:
    import analyze
    import experiment
    import learner

SEED = 2026
SCHEDULE = "randomized_blocks"
N_BLOCKS = 8
BLOCK_LEN = 3
N_RETEST = 20
MODE = "adaptive"
SIMS = 200
ALPHA = 0.05
FORGET_VALUES = [0.02, 0.05, 0.10]
CARRY_VALUES = [0.0, 0.3, 0.6]
LAM_VALUES = [0.0, 0.05, 0.15]
DELTAS = [0.05, 0.10, 0.20, 0.30, 0.50]
EXTENSION_DELTAS = [0.70, 0.80, 0.90, 1.00]
RESULTS_DIR = Path("results")
CSV_PATH = RESULTS_DIR / "mde_sweep2.csv"
PLOT_PATH = RESULTS_DIR / "mde_sweep2.png"
CSV_FIELDS = ["forget", "carry", "lam", "delta", "power"]

def simulate_cell(forget, carry, lam, delta):
    fi = FORGET_VALUES.index(forget)
    ci = CARRY_VALUES.index(carry)
    li = LAM_VALUES.index(lam)
    di = int(round(delta * 1000))
    rng = np.random.default_rng(
        np.random.SeedSequence([SEED, fi, ci, li, di])
    )
    params = learner.LearnerParams(
        forget=forget,
        carry=carry,
        lam=lam,
    )
    detections = 0
    valid_sims = 0
    invalid_sims = 0
    for _ in range(SIMS):
        try:
            result = experiment.run_experiment(
                kind=SCHEDULE,
                n_blocks=N_BLOCKS,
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
        "forget": forget,
        "carry": carry,
        "lam": lam,
        "delta": delta,
        "power": power,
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
                r["forget"],
                r["carry"],
                r["lam"],
                r["delta"],
            ),
        ):
            writer.writerow({
                field: row[field]
                for field in CSV_FIELDS
            })

def calculate_mde80(points):
    points = sorted(points, key=lambda item: item[0])
    points = [
        (delta, power)
        for delta, power in points
        if np.isfinite(power)
    ]
    if not points:
        return None
    if points[0][1] >= 0.80:
        return points[0][0]
    for i in range(1, len(points)):
        x0, y0 = points[i - 1]
        x1, y1 = points[i]
        if y1 >= 0.80 and y0 < 0.80:
            if y1 == y0:
                return x1
            return x0 + (0.80 - y0) * (x1 - x0) / (y1 - y0)
    return None

def get_points(rows, forget, carry, lam):
    return [
        (row["delta"], row["power"])
        for row in rows
        if row["forget"] == forget
        and row["carry"] == carry
        and row["lam"] == lam
    ]

def make_heatmap(rows, mde_results):
    fig, axes = plt.subplots(
        1, 3, figsize=(15, 5), sharey=True
    )
    # Values above 1.00 are displayed at 1.05 and labeled separately.
    plot_values = []
    for lam in LAM_VALUES:
        matrix = np.full(
            (len(FORGET_VALUES), len(CARRY_VALUES)),
            np.nan,
        )
        for i, forget in enumerate(FORGET_VALUES):
            for j, carry in enumerate(CARRY_VALUES):
                value = mde_results[(forget, carry, lam)]
                matrix[i, j] = 1.05 if value is None else value

        plot_values.append(matrix)
    for ax, lam, matrix in zip(axes, LAM_VALUES, plot_values):
        image = ax.imshow(
            matrix,
            origin="lower",
            aspect="auto",
            vmin=0,
            vmax=1.05,
        )
        ax.set_title(f"Learning decay (lam) = {lam}")
        ax.set_xlabel("Carryover")
        ax.set_xticks(range(len(CARRY_VALUES)))
        ax.set_xticklabels(CARRY_VALUES)
        ax.set_yticks(range(len(FORGET_VALUES)))
        ax.set_yticklabels(FORGET_VALUES)
        ax.set_ylabel("Forgetting rate")
        for i, forget in enumerate(FORGET_VALUES):
            for j, carry in enumerate(CARRY_VALUES):
                value = mde_results[(forget, carry, lam)]
                label = ">1.00" if value is None else f"{value:.3f}"
                ax.text(
                    j, i, label,
                    ha="center", va="center",
                    fontsize=9,
                )
    fig.colorbar(
        image,
        ax=axes,
        label="MDE80 (values above 1.00 shown at 1.05)",
        shrink=0.85,
    )
    fig.suptitle(
        "Sweep 2: MDE80 by Forgetting, Carryover, and Learning Decay"
    )
    fig.tight_layout()
    fig.savefig(PLOT_PATH, dpi=200)
    plt.close(fig)

def main():
    global SIMS
    parser = argparse.ArgumentParser(
        description="Sweep 2: test learner parameter sensitivity."
    )
    parser.add_argument("--sims", type=int, default=200)
    args = parser.parse_args()

    if args.sims <= 0:
        parser.error("--sims must be positive.")
    SIMS = args.sims
    # Simulation loops start below this point
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    total_start = time.perf_counter()
    base_cells = (
        len(FORGET_VALUES)
        * len(CARRY_VALUES)
        * len(LAM_VALUES)
        * len(DELTAS)
    )
    print("SWEEP 2")
    print(f"Schedule: {SCHEDULE}")
    print(f"Blocks: {N_BLOCKS}")
    print(f"Simulations per cell: {SIMS}")
    print(f"Initial cells: {base_cells}")
    print(f"Initial simulations: {base_cells * SIMS}")
    print()
    completed = 0
    # First run the exact requested 135-cell grid.
    for forget in FORGET_VALUES:
        for carry in CARRY_VALUES:
            for lam in LAM_VALUES:
                for delta in DELTAS:
                    cell_start = time.perf_counter()
                    row = simulate_cell(
                        forget, carry, lam, delta
                    )
                    rows.append(row)
                    completed += 1
                    power_text = (
                        f"{row['power']:.3f}"
                        if np.isfinite(row["power"])
                        else "N/A"
                    )
                    print(
                        f"[{completed}/{base_cells}] "
                        f"forget={forget:.2f}, "
                        f"carry={carry:.1f}, "
                        f"lam={lam:.2f}, "
                        f"delta={delta:.2f}, "
                        f"power={power_text}, "
                        f"valid={row['valid_sims']}, "
                        f"invalid={row['invalid_sims']}, "
                        f"time={time.perf_counter() - cell_start:.1f}s"
                    )
                    # Save after each cell in case the run is interrupted.
                    save_csv(rows)
    # Extend only settings that have not reached 80% power by delta 0.50.
    print("\nCHECKING WHICH SETTINGS NEED EXTENSION")
    for forget in FORGET_VALUES:
        for carry in CARRY_VALUES:
            for lam in LAM_VALUES:
                points = get_points(rows, forget, carry, lam)
                reached = any(
                    np.isfinite(power) and power >= 0.80
                    for _, power in points
                )
                if reached:
                    continue
                print(
                    f"Extending forget={forget}, "
                    f"carry={carry}, lam={lam}"
                )
                for delta in EXTENSION_DELTAS:
                    row = simulate_cell(
                        forget, carry, lam, delta
                    )
                    rows.append(row)
                    save_csv(rows)
                    power_text = (
                        f"{row['power']:.3f}"
                        if np.isfinite(row["power"])
                        else "N/A"
                    )
                    print(
                        f"  delta={delta:.2f}, power={power_text}, "
                        f"valid={row['valid_sims']}"
                    )
    # Calculate MDE80 for each of the 27 settings.
    mde_results = {}
    print("\nMDE80 RESULTS")
    for forget in FORGET_VALUES:
        for carry in CARRY_VALUES:
            for lam in LAM_VALUES:
                points = get_points(rows, forget, carry, lam)
                mde = calculate_mde80(points)
                mde_results[(forget, carry, lam)] = mde

                label = ">1.00" if mde is None else f"{mde:.3f}"
                print(
                    f"forget={forget:.2f}, carry={carry:.1f}, "
                    f"lam={lam:.2f}: MDE80={label}"
                )
                # Flag decreases in power as delta increases.
                ordered = sorted(points, key=lambda item: item[0])
                finite = [
                    power for _, power in ordered
                    if np.isfinite(power)
                ]
                if any(
                    finite[i] < finite[i - 1] - 0.05
                    for i in range(1, len(finite))
                ):
                    print("  WARNING: non-monotonic power detected.")
    save_csv(rows)
    make_heatmap(rows, mde_results)
    elapsed = time.perf_counter() - total_start
    print("\nSWEEP 2 COMPLETE")
    print(f"CSV: {CSV_PATH}")
    print(f"Heatmap: {PLOT_PATH}")
    print(f"Rows in CSV: {len(rows)}")
    print(f"Runtime: {elapsed / 60:.1f} minutes")

if __name__ == "__main__":
    main()
