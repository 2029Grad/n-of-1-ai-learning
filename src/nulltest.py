import csv
from pathlib import Path
import numpy as np

if __package__:
    from .learner import LearnerParams
    from .experiment import run_experiment
    from .analyze import model_based
else:
    from learner import LearnerParams
    from experiment import run_experiment
    from analyze import model_based

SEED = 2026
N_LEARNERS = 5000
BLOCK_LEN = 3
CONFIGS = [
    (8, 20),
    (8, 40),
    (12, 20),
    (12, 40),
]

def run_null_test():
    rng = np.random.default_rng(SEED)
    params = LearnerParams(lam=0.05)
    rows = []
    for n_blocks, n_retest in CONFIGS:
        rejections = 0
        valid = 0
        estimates = []
        print(
            f"\nRunning model-based null test: "
            f"{n_blocks} blocks, {n_retest} retest problems "
            f"({N_LEARNERS} learners)...",
            flush=True,
        )
        for i in range(N_LEARNERS):
            result = run_experiment(
                kind="randomized_blocks",
                n_blocks=n_blocks,
                block_len=BLOCK_LEN,
                delta=0.0,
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
                    and np.isfinite(p_value)
                ):
                    continue
                valid += 1
                estimates.append(effect)
                if p_value < 0.05:
                    rejections += 1
            except (ValueError, np.linalg.LinAlgError):
                continue
            if (i + 1) % 100 == 0:
                print(
                    f"  {i + 1}/{N_LEARNERS}",
                    flush=True,
                )
        rate = rejections / valid if valid else float("nan")
        rows.append({
            "schedule": "randomized_blocks",
            "analysis": "model_based",
            "n_blocks": n_blocks,
            "block_len": BLOCK_LEN,
            "n_retest": n_retest,
            "simulations": N_LEARNERS,
            "seed": SEED,
            "valid": valid,
            "rejections": rejections,
            "false_positive_rate": rate,
            "mean_estimated_effect": (
                float(np.mean(estimates))
                if estimates else float("nan")
            ),
        })
        print(
            f"False-positive rate: {rate:.3%}",
            flush=True,
        )
    output = (
        Path(__file__).resolve().parent.parent
        / "results"
        / "nulltest_v3.csv"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0].keys())
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved: {output}", flush=True)

if __name__ == "__main__":
    run_null_test()