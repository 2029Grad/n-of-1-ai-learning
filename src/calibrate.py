
import csv
from pathlib import Path
import numpy as np
if __package__:
    from .learner import LearnerParams
    from .experiment import run_experiment
    from .analyze import bayes
else:
    from learner import LearnerParams
    from experiment import run_experiment
    from analyze import bayes


SEED = 2026
N_LEARNERS = 1000
N_BLOCKS = 12
BLOCK_LEN = 3
N_RETEST = 20
MODE = "adaptive"
TAUS = [0.25, 0.5, 1.0]
DELTAS = [0.0, 0.05, 0.10, 0.20]
BINS = [
    ("0-0.5", 0.0, 0.5),
    ("0.5-0.8", 0.5, 0.8),
    ("0.8-0.95", 0.8, 0.95),
    ("0.95-1.0", 0.95, 1.0000001),
]

def simulate_one(delta, params, rng):
    return run_experiment(
        kind="randomized_blocks",
        n_blocks=N_BLOCKS,
        block_len=BLOCK_LEN,
        delta=delta,
        n_retest=N_RETEST,
        mode=MODE,
        params=params,
        rng=rng,
    )

def generate_datasets(rng):
    params = LearnerParams(lam=0.05)
    coverage_data = []
    for _ in range(N_LEARNERS):
        result = simulate_one(0.10, params, rng)
        coverage_data.append((0.10, result))
    calibration_data = []
    for _ in range(N_LEARNERS):
        delta = float(rng.choice(DELTAS))
        result = simulate_one(delta, params, rng)
        calibration_data.append((delta, result))
    return coverage_data, calibration_data

def estimate(result, tau):
    return bayes(
        result["d_hat"],
        result["nA"],
        result["j_index"],
        tau=tau,
    )

def run_coverage(coverage_data, tau):
    covered = 0
    valid = 0
    for true_effect, result in coverage_data:
        try:
            mean, sd, _ = estimate(result, tau)
        except (ValueError, np.linalg.LinAlgError):
            continue
        lower = mean - 1.96 * sd
        upper = mean + 1.96 * sd
        valid += 1
        if lower <= true_effect <= upper:
            covered += 1
    rate = covered / valid if valid else float("nan")
    return {
        "tau": tau,
        "coverage": rate,
        "covered": covered,
        "valid": valid,
    }

def run_calibration(calibration_data, tau):
    bin_results = []
    estimates = []
    for true_effect, result in calibration_data:
        try:
            _, _, p_pos = estimate(result, tau)
        except (ValueError, np.linalg.LinAlgError):
            continue
        estimates.append((true_effect > 0, p_pos))
    for bin_name, lower, upper in BINS:
        selected = [
            (is_positive, p_pos)
            for is_positive, p_pos in estimates
            if lower <= p_pos < upper
        ]
        count = len(selected)
        if count:
            observed_rate = np.mean([
                is_positive for is_positive, _ in selected
            ])
            mean_probability = np.mean([
                p_pos for _, p_pos in selected
            ])
        else:
            observed_rate = float("nan")
            mean_probability = float("nan")
        bin_results.append({
            "tau": tau,
            "bin": bin_name,
            "count": count,
            "mean_p_pos": mean_probability,
            "observed_positive_rate": observed_rate,
        })
    return bin_results, len(estimates)

def save_csv(filename, rows, fieldnames):
    output_path = Path(__file__).resolve().parent.parent
    output_path = output_path / "results" / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved: {output_path}")

def main():
    rng = np.random.default_rng(SEED)

    print("BAYESIAN CALIBRATION")
    print(
        f"Settings: {N_LEARNERS} learners per test, "
        f"{N_BLOCKS} blocks, block length {BLOCK_LEN}, "
        f"{N_RETEST} adaptive retest items, "
        "randomized_blocks"
    )
    coverage_data, calibration_data = generate_datasets(rng)
    coverage_rows = []
    calibration_rows = []
    print("\nCOVERAGE")
    print(f"{'Tau':>8}{'Coverage':>12}{'Valid':>12}")
    for tau in TAUS:
        row = run_coverage(coverage_data, tau)
        coverage_rows.append(row)
        print(
            f"{tau:>8.2f}"
            f"{row['coverage']:>11.1%}"
            f"{row['valid']:>12}"
        )
    best = min(
        coverage_rows,
        key=lambda row: abs(row["coverage"] - 0.95),
    )
    print(f"\nBest coverage tau: {best['tau']}")
    print(
        f"Coverage: {best['coverage']:.1%} "
        "(target: 90%-98%; ideal: 95%)"
    )
    print("\nPROBABILITY CALIBRATION")
    for tau in TAUS:
        rows, valid = run_calibration(calibration_data, tau)
        calibration_rows.extend(rows)

        print(f"\nTau = {tau:.2f} (valid: {valid}/{N_LEARNERS})")
        print(
            f"{'Bin':<12}{'Count':>8}"
            f"{'Mean p_pos':>14}{'Observed > 0':>16}"
        )
        for row in rows:
            mean_p = row["mean_p_pos"]
            observed = row["observed_positive_rate"]

            mean_text = f"{mean_p:.1%}" if np.isfinite(mean_p) else "N/A"
            observed_text = (
                f"{observed:.1%}" if np.isfinite(observed) else "N/A"
            )

            print(
                f"{row['bin']:<12}"
                f"{row['count']:>8}"
                f"{mean_text:>14}"
                f"{observed_text:>16}"
            )
    save_csv(
        "bayes_coverage.csv",
        coverage_rows,
        ["tau", "coverage", "covered", "valid"],
    )
    save_csv(
        "bayes_calibration.csv",
        calibration_rows,
        [
            "tau",
            "bin",
            "count",
            "mean_p_pos",
            "observed_positive_rate",
        ],
    )

if __name__ == "__main__":
    main()
