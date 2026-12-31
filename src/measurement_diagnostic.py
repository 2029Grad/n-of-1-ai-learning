import csv
from pathlib import Path
import numpy as np

if __package__:
    from .adaptive import run_retest, run_retest_fast
else:
    from adaptive import run_retest, run_retest_fast

SEED = 2028
N_SIMULATIONS = 1000
ABILITY_LEVELS = [-1.5, -0.75, 0.0, 0.75, 1.5]
RETEST_LENGTHS = [20, 40]

def run_diagnostic():
    rng = np.random.default_rng(SEED)
    rows = []
    for theta_true in ABILITY_LEVELS:
        for n_retest in RETEST_LENGTHS:
            for mode in ["random", "adaptive"]:
                estimates = []
                print(
                    f"Ability={theta_true}, "
                    f"items={n_retest}, mode={mode}",
                    flush=True,
                )
                for _ in range(N_SIMULATIONS):
                    pool = rng.normal(0, 2.0, 200)

                    if mode == "random":
                        estimate = run_retest(
                            theta_true,
                            pool,
                            n_retest,
                            False,
                            rng,
                        )
                    else:
                        estimate = run_retest_fast(
                            theta_true,
                            pool,
                            n_retest,
                            rng,
                        )
                    estimates.append(estimate)
                estimates = np.asarray(estimates)
                errors = estimates - theta_true
                rows.append({
                    "theta_true": theta_true,
                    "n_retest": n_retest,
                    "mode": mode,
                    "simulations": N_SIMULATIONS,
                    "mean_estimate": float(np.mean(estimates)),
                    "bias": float(np.mean(errors)),
                    "rmse": float(np.sqrt(np.mean(errors ** 2))),
                    "mean_absolute_error": float(
                        np.mean(np.abs(errors))
                    ),
                })
                print(
                    f"  Mean={np.mean(estimates):.3f}, "
                    f"Bias={np.mean(errors):.3f}, "
                    f"RMSE={np.sqrt(np.mean(errors ** 2)):.3f}",
                    flush=True,
                )
    output = (
        Path(__file__).resolve().parent.parent
        / "results"
        / "measurement_diagnostic_v1.csv"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=list(rows[0].keys()),
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved: {output}", flush=True)

if __name__ == "__main__":
    run_diagnostic()