import csv, itertools, json, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from src.experiment import run_experiment
from src.learner import LearnerParams
from src.analyze import paired_pairs, model_based

SIGNS = np.array(list(itertools.product([1, -1], repeat=12)))  # all 4,096 assignments
SETTINGS = {"matched (any c)": {}, "f=0.02": dict(forget=.02), "f=0.10": dict(forget=.10),
            "lam=0": dict(lam=0), "lam=0.15": dict(lam=.15)}

def simulate(s, kw):
    rng = np.random.default_rng([99, s])
    return run_experiment("randomized_blocks", 24, 3, 0.0, 40, "adaptive", LearnerParams(**kw), rng)

def flip_p(gain, nA):
    d = (gain[0::2] - gain[1::2]) * np.where(nA[0::2] == 3, 1, -1) / 3
    return np.mean(np.abs(SIGNS @ d / 12) >= abs(d.mean()) - 1e-12)

def check():
    # 1. brute force: relabel the blocks in all 4,096 ways and recompute the statistic
    r = simulate(0, {})
    gain = np.array(r["d_hat"])
    stat = lambda n: (gain[n == 3].sum() - gain[n == 0].sum()) / 36
    observed = abs(stat(np.array(r["nA"])))
    brute = np.mean([abs(stat(np.array([x for sg in row for x in ((3, 0) if sg == 1 else (0, 3))])))
                     >= observed - 1e-12 for row in SIGNS])
    assert np.isclose(brute, flip_p(gain, np.array(r["nA"])))
    # 2. carryover cannot change anything when delta = 0
    for s in range(100):
        a, b, c = (simulate(s, dict(carry=x)) for x in (0.0, 0.3, 0.6))
        assert np.array_equal(a["d_hat"], b["d_hat"]) and np.array_equal(b["d_hat"], c["d_hat"])
    print("checks passed", flush=True)

def count(name, start, stop):
    k = np.zeros(3)
    for s in range(start, stop):
        r = simulate(s, SETTINGS[name])
        k += [paired_pairs(r["d_hat"], r["nA"], 3)[2] < .05,
              flip_p(np.array(r["d_hat"]), np.array(r["nA"])) < .05,
              model_based(r["theta_hat"], r["schedule"], 3, LearnerParams())[2] < .05]
    return k

def save(rows):
    with open(Path("results") / "null_check.csv", "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)

def row(name, k, runs):
    return dict(setting=name, runs=runs, paired_t=k[0]/runs, sign_flip=k[1]/runs, model_based=k[2]/runs)

if __name__ == "__main__":
    check()
    rows = []
    for name in SETTINGS:
        rows.append(row(name, count(name, 0, 10000), 10000))
        print(rows[-1], flush=True); save(rows)