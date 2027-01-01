import csv, sys
from pathlib import Path
import numpy as np
from scipy.stats import t
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from src.experiment import run_experiment
from src.learner import LearnerParams
from src.analyze import trend_ols, paired_pairs

def cell(method, nb, q, pool, delta, runs, seed=2026):
    est, det, cov = [], 0, 0
    for s in range(runs):
        rng = np.random.default_rng([seed, nb, q, int(pool*10), int(round(delta*1000)), s])
        r = run_experiment("randomized_blocks", nb, 3, delta, q, "adaptive", LearnerParams(), rng, pool_sd=pool)
        if method == "trend":
            e, se, p = trend_ols(r["d_hat"], r["nA"], r["j_index"]); df = nb - 3
        else:
            e, se, p = paired_pairs(r["d_hat"], r["nA"], 3); df = nb // 2 - 1
        est.append(e); det += (p < 0.05 and e > 0); cov += abs(e - delta) <= t.ppf(.975, df) * se
    return dict(method=method, sessions=nb*3, retest=q, pool_sd=pool, delta=delta, runs=runs,
                power=det/runs, mean_est=float(np.mean(est)), coverage=cov/runs)

def write(name, cells):
    out = Path("results") / name
    with out.open("w", newline="") as f:
        w = None
        for args in cells:
            row = cell(*args)
            w = w or csv.DictWriter(f, row.keys())
            if f.tell() == 0: w.writeheader()
            w.writerow(row); f.flush(); print(row, flush=True)

if __name__ == "__main__":
    bridge = []
    for d in (0.3, 1.0):
        for m, nb, q, pool in [("trend",12,20,1.0), ("trend",12,20,2.0), ("paired",12,20,2.0),
                               ("paired",12,40,2.0), ("paired",24,40,2.0), ("paired",36,40,2.0)]:
            bridge.append((m, nb, q, pool, d, 1000))
    write("reconciliation.csv", bridge)
    grid = []
    for d in (0.0, 0.05, 0.1, 0.15, 0.2, 0.3):
        for nb in (8, 12, 24, 36):
            for q in (10, 20, 40):
                runs = 1000 if d else (5000 if nb == 8 else 2000)
                grid.append(("paired", nb, q, 2.0, d, runs))
    write("design_grid.csv", grid)
