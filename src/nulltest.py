
import csv
import sys
from pathlib import Path
import numpy as np

if __package__:
    from .learner import LearnerParams
    from .experiment import run_experiment
    from .analyze import naive_test, trend_ols
else:
    from learner import LearnerParams
    from experiment import run_experiment
    from analyze import naive_test, trend_ols

SEED = 2026
N_LEARNERS = 1000
N_BLOCKS = 12
BLOCK_LEN = 3
N_RETEST = 20
MODE = "adaptive"
ALPHA = 0.05

SCHEDULES = ["blocked", "randomized_blocks", "interleaved"]

def simulate_one(kind, delta, params, rng):
    return run_experiment(
        kind=kind,
        n_blocks=N_BLOCKS,
        block_len=BLOCK_LEN,
        delta=delta,
        n_retest=N_RETEST,
        mode=MODE,
        params=params,
        rng=rng,
    )

def run_null_test(rng):
    params = LearnerParams(lam=0.05)
    rows = []
    for kind in SCHEDULES:
        naive_rejections = 0
        naive_valid = 0
        ols_rejections = 0
        ols_valid = 0
        for _ in range(N_LEARNERS):
            result = simulate_one(kind, 0.0, params, rng)
            d_hat = result["d_hat"]
            nA = result["nA"]
            j = result["j_index"]
            # Naive comparison: only requested for blocked and randomized-block schedules.
            if kind in ["blocked", "randomized_blocks"]:
                try:
                    _, p_value = naive_test(
                        d_hat, nA, BLOCK_LEN
                    )
                    naive_valid += 1
                    if p_value < ALPHA:
                        naive_rejections += 1
                except ValueError:
                    pass
            # Time-adjusted OLS: all three schedules.
            try:
                _, _, p_value = trend_ols(d_hat, nA, j)
                ols_valid += 1
                if p_value < ALPHA:
                    ols_rejections += 1
            except ValueError:
                pass
        naive_rate = (
            naive_rejections / naive_valid
            if naive_valid else None
        )
        ols_rate = (
            ols_rejections / ols_valid
            if ols_valid else None
        )
        rows.append({
            "schedule": kind,
            "naive_false_positive_rate": naive_rate,
            "naive_valid": naive_valid,
            "trend_ols_false_positive_rate": ols_rate,
            "trend_ols_valid": ols_valid,
        })
    return rows

def run_recovery_check(rng, delta=0.10):
    params = LearnerParams(lam=0.05)
    estimates = []
    for _ in range(N_LEARNERS):
        result = simulate_one(
            "randomized_blocks", delta, params, rng
        )
        try:
            effect, _, _ = trend_ols(
                result["d_hat"],
                result["nA"],
                result["j_index"],
            )
            estimates.append(effect)
        except ValueError:
            continue
    if not estimates:
        raise RuntimeError("No valid recovery estimates.")
    return float(np.mean(estimates)), len(estimates)

def main():
    rng = np.random.default_rng(SEED)
    print("NULL TEST")
    print(
        f"Settings: {N_LEARNERS} learners per schedule, "
        f"{N_BLOCKS} blocks, block length {BLOCK_LEN}, "
        f"{N_RETEST} adaptive retest items, delta=0"
    )
    rows = run_null_test(rng)
    print("\nFalse-positive rates")
    print(
        f"{'Schedule':<22}"
        f"{'Naive':>12}"
        f"{'Trend OLS':>14}"
    )
    for row in rows:
        naive = row["naive_false_positive_rate"]
        ols = row["trend_ols_false_positive_rate"]
        naive_text = (
            f"{naive:.3%}" if naive is not None else "N/A"
        )
        ols_text = (
            f"{ols:.3%}" if ols is not None else "N/A"
        )
        print(
            f"{row['schedule']:<22}"
            f"{naive_text:>12}"
            f"{ols_text:>14}"
        )
    output_path = Path(__file__).resolve().parent.parent
    output_path = output_path / "results" / "nulltest.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "schedule",
                "naive_false_positive_rate",
                "naive_valid",
                "trend_ols_false_positive_rate",
                "trend_ols_valid",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved: {output_path}")
    print("\nRECOVERY CHECK")
    recovery_mean, valid = run_recovery_check(rng)
    print("True effect: 0.100")
    print(f"Mean estimated effect: {recovery_mean:.4f}")
    print(f"Valid estimates: {valid}/{N_LEARNERS}")
    print(
        f"Relative error: "
        f"{abs(recovery_mean - 0.10) / 0.10:.1%}"
    )

if __name__ == "__main__":
    main()
