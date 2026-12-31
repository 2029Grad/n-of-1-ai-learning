
import csv
from pathlib import Path
import numpy as np
from scipy.stats import t

if __package__:
    from .learner import LearnerParams
    from .experiment import run_experiment
    from .analyze import model_based
else:
    from learner import LearnerParams
    from experiment import run_experiment
    from analyze import model_based

SEED = 2027
N_LEARNERS = 3000
BLOCK_LEN = 3
TRUE_DELTA = 0.10
CONFIGS = [
    (8, 20),
    (8, 40),
    (12, 20),
    (12, 40),
]

def run_coverage_test():
    rng = np.random.default_rng(SEED)
    params = LearnerParams(lam=0.05)
    rows = []
    for n_blocks, n_retest in CONFIGS:
        covered = 0
        valid = 0
        estimates = []
        standard_errors = []
        # Match the degrees of freedom used by model_based().
        df = n_blocks - 1
        critical_value = t.ppf(0.975, df=df)
        print(
            f"\nTesting 95% CI coverage: "
            f"{n_blocks} blocks, {n_retest} retest problems "
            f"({N_LEARNERS} learners)...",
            flush=True,
        )
        for i in range(N_LEARNERS):
            result = run_experiment(
                kind="randomized_blocks",
                n_blocks=n_blocks,
                block_len=BLOCK_LEN,
                delta=TRUE_DELTA,
                n_retest=n_retest,
                mode="adaptive",
                params=params,
                rng=rng,
                pool_sd=2.0,
            )
            try:
                effect, se, p_value = model_based(
                    theta_hat=result["theta_hat"],
                    schedule=result["schedule"],
                    block_len=BLOCK_LEN,
                    params=params,
                )
                if not (
                    np.isfinite(effect)
                    and np.isfinite(se)
                    and se > 0
                ):
                    continue
                lower = effect - critical_value * se
                upper = effect + critical_value * se
                valid += 1
                estimates.append(effect)
                standard_errors.append(se)
                if lower <= TRUE_DELTA <= upper:
                    covered += 1
            except (ValueError, np.linalg.LinAlgError):
                continue
            if (i + 1) % 100 == 0:
                print(
                    f"  {i + 1}/{N_LEARNERS}",
                    flush=True,
                )
        coverage = covered / valid if valid else float("nan")
        rows.append({
            "schedule": "randomized_blocks",
            "analysis": "model_based",
            "true_delta": TRUE_DELTA,
            "n_blocks": n_blocks,
            "block_len": BLOCK_LEN,
            "n_retest": n_retest,
            "simulations": N_LEARNERS,
            "seed": SEED,
            "valid": valid,
            "covered": covered,
            "coverage": coverage,
            "mean_estimated_effect": (
                float(np.mean(estimates))
                if estimates else float("nan")
            ),
            "bias": (
                float(np.mean(estimates) - TRUE_DELTA)
                if estimates else float("nan")
            ),
            "mean_standard_error": (
                float(np.mean(standard_errors))
                if standard_errors else float("nan")
            ),
        })
        print(
            f"95% CI coverage: {coverage:.3%}",
            flush=True,
        )
    output = (
        Path(__file__).resolve().parent.parent
        / "results"
        / "coverage_v1.csv"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0].keys())
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved: {output}", flush=True)

if __name__ == "__main__":
    run_coverage_test()
