import csv
import itertools
import time
from pathlib import Path
import numpy as np
from analyze import levels_ols, paired_pairs, trend_ols
from experiment import run_experiment
from learner import LearnerParams

SEED = 2026
SIMS = 300
BLOCK_LEN = 3
SCHEDULES = {
    "randomized_blocks": ["levels_ols", "paired_pairs"],
    "interleaved": ["trend_ols"],
}
N_BLOCKS_VALUES = [8, 12, 24, 36]
N_RETEST_VALUES = [20, 40]
DELTAS = [
    0.01, 0.02, 0.03,
    0.05, 0.08, 0.10,
    0.15, 0.20, 0.30,
]
POOL_SD = 2.0
ALPHA = 0.05
ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "results"
OUTPUT_FILE = RESULTS_DIR / "mde_v2.csv"

def analyze_result(analysis_name, result):
    if analysis_name == "levels_ols":
        return levels_ols(
            result["theta_hat"],
            result["nA"],
            BLOCK_LEN,
        )
    if analysis_name == "paired_pairs":
        return paired_pairs(
            result["d_hat"],
            result["nA"],
            BLOCK_LEN,
        )
    if analysis_name == "trend_ols":
        return trend_ols(
            result["d_hat"],
            result["nA"],
            result["j_index"],
        )
    raise ValueError(f"Unknown analysis: {analysis_name}")

def run_cell(
    schedule,
    analysis_name,
    n_blocks,
    n_retest,
    delta,
    cell_number,
):
    params = LearnerParams()
    estimates = []
    standard_errors = []
    p_values = []
    for sim in range(SIMS):
        # Each simulation gets a reproducible, distinct random stream.
        rng = np.random.default_rng(
            SEED + cell_number * 1_000_000 + sim
        )
        try:
            result = run_experiment(
                kind=schedule,
                n_blocks=n_blocks,
                block_len=BLOCK_LEN,
                delta=delta,
                n_retest=n_retest,
                mode="adaptive",
                params=params,
                rng=rng,
                pool_sd=POOL_SD,
            )
            estimate, standard_error, p_value = analyze_result(
                analysis_name,
                result,
            )
            if not (
                np.isfinite(estimate)
                and np.isfinite(standard_error)
                and np.isfinite(p_value)
            ):
                continue
            estimates.append(estimate)
            standard_errors.append(standard_error)
            p_values.append(p_value)
        except (ValueError, np.linalg.LinAlgError, FloatingPointError):
            # Invalid simulations are counted but not treated as successes.
            continue
    valid = len(estimates)
    if valid == 0:
        power = float("nan")
        mean_estimate = float("nan")
        mean_se = float("nan")
    else:
        estimates_array = np.asarray(estimates)
        p_values_array = np.asarray(p_values)
        # Power requires statistical significance AND a positive estimate.
        successes = (
            (p_values_array < ALPHA)
            & (estimates_array > 0)
        )
        power = float(np.mean(successes))
        mean_estimate = float(np.mean(estimates_array))
        mean_se = float(np.mean(standard_errors))
    return {
        "schedule": schedule,
        "analysis": analysis_name,
        "n_blocks": n_blocks,
        "block_len": BLOCK_LEN,
        "n_retest": n_retest,
        "delta": delta,
        "points_per_10_sessions": 250 * delta,
        "pool_sd": POOL_SD,
        "simulations_attempted": SIMS,
        "valid_simulations": valid,
        "invalid_simulations": SIMS - valid,
        "power": power,
        "mean_estimate": mean_estimate,
        "mean_standard_error": mean_se,
    }

def save_results(rows):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys()),
        )
        writer.writeheader()
        writer.writerows(rows)

def add_mde80_columns(rows):
    groups = {}
    for row in rows:
        key = (
            row["schedule"],
            row["analysis"],
            row["n_blocks"],
            row["n_retest"],
        )
        groups.setdefault(key, []).append(row)
    for group in groups.values():
        group.sort(key=lambda row: row["delta"])
        first_crossing = None
        sustained_crossing = None
        for i, row in enumerate(group):
            if row["power"] >= 0.80:
                if first_crossing is None:
                    first_crossing = row["delta"]
                remaining_powers = [
                    later["power"] for later in group[i:]
                ]
                if all(power >= 0.80 for power in remaining_powers):
                    sustained_crossing = row["delta"]
                    break
        for row in group:
            row["first_delta_at_80"] = (
                first_crossing if first_crossing is not None else ""
            )
            row["sustained_mde80_delta"] = (
                sustained_crossing
                if sustained_crossing is not None
                else ""
            )
            row["sustained_mde80_points"] = (
                250 * sustained_crossing
                if sustained_crossing is not None
                else ""
            )

def main():
    grid = list(itertools.product(
        SCHEDULES.items(),
        N_BLOCKS_VALUES,
        N_RETEST_VALUES,
        DELTAS,
    ))
    total_cells = len(grid)
    rows = []
    start = time.time()
    print("MDE V2 SWEEP")
    print(f"Grid cells: {total_cells}")
    print(f"Simulations per cell: {SIMS}")
    print(f"Total attempted simulations: {total_cells * SIMS}")
    print(f"Item pool: N(0, {POOL_SD})")
    print(f"Output: {OUTPUT_FILE}")
    print()
    for cell_number, (
        schedule_entry,
        n_blocks,
        n_retest,
        delta,
    ) in enumerate(grid, start=1):
        schedule, analyses = schedule_entry
        for analysis_name in analyses:
            print(
                f"[{cell_number}/{total_cells}] "
                f"{schedule}, {analysis_name}, "
                f"blocks={n_blocks}, retest={n_retest}, "
                f"delta={delta:.2f}",
                flush=True,
            )
            row = run_cell(
                schedule=schedule,
                analysis_name=analysis_name,
                n_blocks=n_blocks,
                n_retest=n_retest,
                delta=delta,
                cell_number=cell_number * 10 + analyses.index(
                    analysis_name
                ),
            )
            rows.append(row)
            add_mde80_columns(rows)
            save_results(rows)
            print(
                f"    valid={row['valid_simulations']}/{SIMS}, "
                f"power={row['power']:.3f}",
                flush=True,
            )
    elapsed = time.time() - start

    print()
    print("SWEEP COMPLETE")
    print(f"Saved: {OUTPUT_FILE}")
    print(f"Rows: {len(rows)}")
    print(f"Elapsed time: {elapsed / 60:.1f} minutes")

if __name__ == "__main__":
    main()