
import csv
from pathlib import Path
import numpy as np

if __package__:
    from .learner import LearnerParams
    from .experiment import run_experiment
    from .analyze import (
        naive_test,
        trend_ols,
        levels_ols,
        paired_pairs,
    )
else:
    from learner import LearnerParams
    from experiment import run_experiment
    from analyze import (
        naive_test,
        trend_ols,
        levels_ols,
        paired_pairs,
    )

SEED = 2026
N_LEARNERS = 1000
N_BLOCKS = 12
BLOCK_LEN = 3
N_RETEST = 20
ALPHA = 0.05
SCHEDULES = ["blocked", "randomized_blocks", "interleaved"]
ANALYSES = [
    "naive",
    "trend_ols",
    "levels_ols",
    "paired_pairs",
]

def run_null_test():
    rng = np.random.default_rng(SEED)
    params = LearnerParams(lam=0.05)
    counts = {
        schedule: {
            name: {"rejections": 0, "valid": 0}
            for name in ANALYSES
        }
        for schedule in SCHEDULES
    }
    for schedule in SCHEDULES:
        print(f"\nRunning {schedule}...", flush=True)
        for i in range(N_LEARNERS):
            result = run_experiment(
                kind=schedule,
                n_blocks=N_BLOCKS,
                block_len=BLOCK_LEN,
                delta=0.0,
                n_retest=N_RETEST,
                mode="adaptive",
                params=params,
                rng=rng,
                pool_sd=2.0,
            )
            d_hat = result["d_hat"]
            nA = result["nA"]
            j = result["j_index"]
            theta_hat = result["theta_hat"]
            tests = {}
            if schedule in ["blocked", "randomized_blocks"]:
                tests["naive"] = lambda: naive_test(
                    d_hat, nA, BLOCK_LEN
                )
            tests["trend_ols"] = lambda: trend_ols(
                d_hat, nA, j
            )
            tests["levels_ols"] = lambda: levels_ols(
                theta_hat, nA, BLOCK_LEN
            )
            if schedule == "randomized_blocks":
                tests["paired_pairs"] = lambda: paired_pairs(
                    d_hat, nA, BLOCK_LEN
                )
            for name, test in tests.items():
                try:
                    _, _, p_value = test()
                    if np.isfinite(p_value):
                        counts[schedule][name]["valid"] += 1
                        if p_value < ALPHA:
                            counts[schedule][name]["rejections"] += 1
                except (ValueError, np.linalg.LinAlgError):
                    pass
            if (i + 1) % 100 == 0:
                print(
                    f"  {i + 1}/{N_LEARNERS}",
                    flush=True,
                )
    rows = []
    for schedule in SCHEDULES:
        row = {"schedule": schedule}
        for name in ANALYSES:
            valid = counts[schedule][name]["valid"]
            rejections = counts[schedule][name]["rejections"]
            rate = rejections / valid if valid else None
            row[f"{name}_rate"] = rate
            row[f"{name}_valid"] = valid
        rows.append(row)
    print("\nFALSE-POSITIVE RATES")
    print(f"{'Schedule':<22}", end="")
    for name in ANALYSES:
        print(f"{name:>16}", end="")
    print()
    for row in rows:
        print(f"{row['schedule']:<22}", end="")
        for name in ANALYSES:
            rate = row[f"{name}_rate"]
            label = f"{rate:.3%}" if rate is not None else "N/A"
            print(f"{label:>16}", end="")
        print()
    output = Path(__file__).resolve().parent.parent
    output = output / "results" / "nulltest_v2.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    fields = ["schedule"]
    for name in ANALYSES:
        fields.extend([f"{name}_rate", f"{name}_valid"])
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved: {output}")
    print("\nSAFE ANALYSES: target false-positive rate is 3.5%-6.5%.")
    for row in rows:
        for name in ANALYSES:
            rate = row[f"{name}_rate"]
            if rate is not None and 0.035 <= rate <= 0.065:
                print(f"  {row['schedule']}: {name} = {rate:.3%}")

if __name__ == "__main__":
    run_null_test()
