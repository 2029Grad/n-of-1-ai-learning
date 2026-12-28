
import csv
import itertools
import math
import os
import time
from pathlib import Path
import numpy as np
from analyze import levels_ols, paired_pairs, trend_ols
from experiment import run_experiment
from learner import LearnerParams

# Experiment settings — preserve the original design.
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
TEMP_FILE = RESULTS_DIR / "mde_v2.tmp.csv"
FIELDNAMES = [
    "schedule",
    "analysis",
    "n_blocks",
    "block_len",
    "n_retest",
    "delta",
    "points_per_10_sessions",
    "pool_sd",
    "simulations_attempted",
    "valid_simulations",
    "invalid_simulations",
    "power",
    "mean_estimate",
    "mean_standard_error",
    "first_delta_at_80",
    "sustained_mde80_delta",
    "sustained_mde80_points",
]

def configuration_key(row):
    return (
        row["schedule"],
        row["analysis"],
        int(row["n_blocks"]),
        int(row["block_len"]),
        int(row["n_retest"]),
        round(float(row["delta"]), 8),
        round(float(row["pool_sd"]), 8),
        int(row["simulations_attempted"]),
    )

def expected_keys():
    keys = set()
    for (schedule, analyses), n_blocks, n_retest, delta in itertools.product(
        SCHEDULES.items(),
        N_BLOCKS_VALUES,
        N_RETEST_VALUES,
        DELTAS,
    ):
        for analysis in analyses:
            keys.add((
                schedule,
                analysis,
                n_blocks,
                BLOCK_LEN,
                n_retest,
                round(delta, 8),
                round(POOL_SD, 8),
                SIMS,
            ))
    return keys

def load_existing_results():
    if not OUTPUT_FILE.exists():
        print("No existing CSV found. Starting a fresh sweep.")
        return [], set()
    with OUTPUT_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("Existing CSV has no header.")
        missing = set(FIELDNAMES) - set(reader.fieldnames)
        if missing:
            raise ValueError(
                f"Existing CSV is missing columns: {sorted(missing)}"
            )
        rows = list(reader)
    valid_keys = expected_keys()
    completed = set()
    for row in rows:
        key = configuration_key(row)
        if key not in valid_keys:
            raise ValueError(
                f"Incompatible configuration in existing CSV: {key}"
            )
        if key in completed:
            raise ValueError(
                f"Duplicate configuration in existing CSV: {key}"
            )
        completed.add(key)
    print(f"Loaded {len(rows)} existing result rows.")
    return rows, completed

def save_results(rows):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    with TEMP_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)
        file.flush()
        os.fsync(file.fileno())
    os.replace(TEMP_FILE, OUTPUT_FILE)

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
        except (
            ValueError,
            np.linalg.LinAlgError,
            FloatingPointError,
        ):
            continue
    valid = len(estimates)
    if valid == 0:
        power = float("nan")
        mean_estimate = float("nan")
        mean_se = float("nan")
    else:
        estimates_array = np.asarray(estimates)
        p_values_array = np.asarray(p_values)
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
        "first_delta_at_80": "",
        "sustained_mde80_delta": "",
        "sustained_mde80_points": "",
    }

def add_mde80_columns(rows):
    groups = {}
    for row in rows:
        key = (
            row["schedule"],
            row["analysis"],
            int(row["n_blocks"]),
            int(row["n_retest"]),
        )
        groups.setdefault(key, []).append(row)
    for group in groups.values():
        group.sort(key=lambda row: float(row["delta"]))
        first_crossing = None
        sustained_crossing = None
        for i, row in enumerate(group):
            power = float(row["power"])
            if math.isfinite(power) and power >= 0.80:
                if first_crossing is None:
                    first_crossing = float(row["delta"])
                remaining = [
                    float(later["power"])
                    for later in group[i:]
                ]
                if all(
                    math.isfinite(p) and p >= 0.80
                    for p in remaining
                ):
                    sustained_crossing = float(row["delta"])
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
    total_analyses = sum(
        len(analyses)
        for _, analyses in SCHEDULES.items()
    ) * len(N_BLOCKS_VALUES) * len(N_RETEST_VALUES) * len(DELTAS)
    rows, completed = load_existing_results()
    start = time.time()
    print("\nMDE V2 RESUMABLE SWEEP")
    print(f"Configuration groups: {total_cells}")
    print(f"Analysis rows: {total_analyses}")
    print(f"Simulations per analysis: {SIMS}")
    print(f"Total simulation-analysis runs: {total_analyses * SIMS}")
    print(f"Already completed: {len(completed)}/{total_analyses}")
    print(f"Remaining: {total_analyses - len(completed)}")
    print(f"Item pool: N(0, {POOL_SD})")
    print(f"Output: {OUTPUT_FILE}\n")
    save_results(rows)
    finished = len(completed)
    for cell_number, (
        schedule_entry,
        n_blocks,
        n_retest,
        delta,
    ) in enumerate(grid, start=1):
        schedule, analyses = schedule_entry
        for analysis_index, analysis_name in enumerate(analyses):
            cell_id = cell_number * 10 + analysis_index
            key = (
                schedule,
                analysis_name,
                n_blocks,
                BLOCK_LEN,
                n_retest,
                round(delta, 8),
                round(POOL_SD, 8),
                SIMS,
            )
            if key in completed:
                continue
            print(
                f"\n[{finished + 1}/{total_analyses}] "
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
                cell_number=cell_id,
            )
            rows.append(row)
            completed.add(key)
            finished += 1
            add_mde80_columns(rows)
            save_results(rows)
            print(
                f"    valid={row['valid_simulations']}/{SIMS}, "
                f"power={row['power']:.3f}",
                flush=True,
            )
            elapsed = (time.time() - start) / 60
            print(
                f"    Progress: {finished}/{total_analyses}; "
                f"elapsed this run: {elapsed:.1f} min",
                flush=True,
            )
    add_mde80_columns(rows)
    save_results(rows)
    elapsed = (time.time() - start) / 60
    print("\nSWEEP COMPLETE")
    print(f"Saved: {OUTPUT_FILE}")
    print(f"Rows: {len(rows)}")
    print(f"Elapsed this run: {elapsed:.1f} minutes")

if __name__ == "__main__":
    main()
