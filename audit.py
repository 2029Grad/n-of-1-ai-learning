import csv, itertools, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from src.experiment import run_experiment
from src.learner import LearnerParams
from src.analyze import paired_pairs

SIGNS = np.array(list(itertools.product([1, -1], repeat=12)))  # all 4,096 assignments

def audit(runs=10000, carry=0.0, seed=99, start=0):
    flip = pt = 0
    ai_first = np.zeros(12)
    for s in range(start, start + runs):
        rng = np.random.default_rng([seed, s])
        r = run_experiment("randomized_blocks", 24, 3, 0.0, 40, "adaptive", LearnerParams(carry=carry), rng)
        n = np.array(r["nA"]); g = np.array(r["d_hat"])
        # every pair must hold exactly one AI block (3 AI sessions) and one without
        assert np.all(n[0::2] + n[1::2] == 3) and set(n) <= {0, 3}
        first = np.where(n[0::2] == 3, 1, -1); ai_first += first == 1
        d = (g[0::2] - g[1::2]) * first / 3
        p = np.mean(np.abs(SIGNS @ d / 12) >= abs(d.mean()) - 1e-12)
        flip += p < 0.05
        pt += paired_pairs(r["d_hat"], r["nA"], 3)[2] < 0.05
    return dict(runs=runs, carry=carry, reject_sign_flip=flip/runs, reject_paired_t=pt/runs,
                ai_first_min=ai_first.min()/runs, ai_first_max=ai_first.max()/runs)

if __name__ == "__main__":
    row = audit()
    with open(Path("results") / "randomization_audit.csv", "w", newline="") as f:
        w = csv.DictWriter(f, row.keys()); w.writeheader(); w.writerow(row)
    print(row)
