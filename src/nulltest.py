
import csv
from pathlib import Path
import numpy as np
if __package__:
    from .learner import LearnerParams
    from .experiment import run_experiment
    from .analyze import paired_pairs
else:
    from learner import LearnerParams
    from experiment import run_experiment
    from analyze import paired_pairs

SEED = 2026
N_LEARNERS = 500
BLOCK_LEN = 3
CONFIGS = [
    (24, 20),
    (24, 40),
    (36, 20),
    (36, 40),
]

def run_null_test():
    rng = np.random.default_rng(SEED)
    params = LearnerParams(lam=0.05)
    rows = []
    for n_blocks, n_retest in CONFIGS:
        rejections = 0
        valid = 0
        print(
            f"\nRunning randomized_blocks / paired_pairs: "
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
                _, _, p_value = paired_pairs(
                    result["d_hat"],
                    result["nA"],
                    BLOCK_LEN,
                )
                if np.isfinite(p_value):
                    valid += 1
                    if p_value < 0.05:
                        rejections += 1
            except (ValueError, np.linalg.LinAlgError):
                pass
            if (i + 1) % 100 == 0:
                print(f"  {i + 1}/{N_LEARNERS}", flush=True)
        rate = rejections / valid if valid else None
        rows.append({
            "schedule": "randomized_blocks",
            "analysis": "paired_pairs",
            "n_blocks": n_blocks,
            "block_len": BLOCK_LEN,
            "n_retest": n_retest,
            "simulations": N_LEARNERS,
            "seed": SEED,
            "valid": valid,
            "rejections": rejections,
            "false_positive_rate": rate,
        })
        label = f"{rate:.3%}" if rate is not None else "N/A"
        print(f"False-positive rate: {label}", flush=True)
    output = (
        Path(__file__).resolve().parent.parent
        / "results"
        / "nulltest_v3.csv"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "schedule",
        "analysis",
        "n_blocks",
        "block_len",
        "n_retest",
        "simulations",
        "seed",
        "valid",
        "rejections",
        "false_positive_rate",
    ]
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved: {output}", flush=True)

if __name__ == "__main__":
    run_null_test()
