import csv, itertools, sys
from pathlib import Path
import numpy as np
from scipy.stats import t
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
import src.adaptive, src.experiment
from src.experiment import run_experiment
from src.learner import LearnerParams
from src.analyze import paired_pairs, model_based

def save(name, rows):
    w = None
    with open(Path("results") / name, "w", newline="") as f:
        for row in rows:
            if w is None:
                w = csv.DictWriter(f, row.keys()); w.writeheader()
            w.writerow(row); f.flush(); print(row, flush=True)

SCENARIOS = [("matched", {}), ("f=0.02", dict(forget=.02)), ("f=0.10", dict(forget=.10)),
             ("c=0", dict(carry=0)), ("c=0.6", dict(carry=.6)), ("lam=0", dict(lam=0)),
             ("lam=0.15", dict(lam=.15))]

def misspec(runs=1000):
    signs = np.array(list(itertools.product([1, -1], repeat=12)))  # 12 block pairs
    for delta in (0.0, 0.1):
        for k, (name, kw) in enumerate(SCENARIOS):
            pt = sf = mb = mcov = 0; est = []; se_ = []; target = []; mest = []
            for s in range(runs):
                rng = np.random.default_rng([11, k, int(delta*1000), s])
                r = run_experiment("randomized_blocks", 24, 3, delta, 40, "adaptive", LearnerParams(**kw), rng)
                e, se, p = paired_pairs(r["d_hat"], r["nA"], 3)
                pt += p < .05; est.append(e); se_.append(se)
                target.append(paired_pairs(r["d_true"], r["nA"], 3)[0] if delta else 0)
                d = np.array([(r["d_hat"][i]-r["d_hat"][i+1]) * (1 if r["nA"][i] == 3 else -1) / 3
                              for i in range(0, 24, 2)])
                sf += np.mean(np.abs(signs @ d / 12) >= abs(d.mean()) - 1e-12) < .05
                # the model-based method always assumes the default parameters
                e2, se2, p2 = model_based(r["theta_hat"], r["schedule"], 3, LearnerParams())
                mb += p2 < .05; mest.append(e2); mcov += abs(e2-delta) <= t.ppf(.975, 23)*se2
            est, se_, g = np.array(est), np.array(se_), np.mean(target)
            yield dict(scenario=name, delta=delta, reject_paired_t=pt/runs, reject_sign_flip=sf/runs,
                       reject_model=mb/runs, paired_est=est.mean(), paired_target=g,
                       paired_cov_target=np.mean(np.abs(est-g) <= t.ppf(.975, 11)*se_),
                       model_est=np.mean(mest), model_cov_delta=mcov/runs)

def ceiling(runs=500):
    measure, grid = src.experiment.measure, src.adaptive.GRID
    for nb, delta in ((12, 1.0), (36, 0.3)):
        for setting in ("current", "true_skill", "widened"):
            src.experiment.measure, src.adaptive.GRID, pool = measure, grid, 2.0
            if setting == "true_skill":
                src.experiment.measure = lambda th, mode, n, p, rng: th
            if setting == "widened":  # wider bank, estimate range and prior
                pool, src.adaptive.GRID = 8.0, np.linspace(-30, 30, 3001)
                src.experiment.measure = lambda th, mode, n, p, rng: src.adaptive.run_retest_fast(th, p, n, rng, prior_sd=10)
            est = []; det = 0
            for s in range(runs):
                rng = np.random.default_rng([7, nb, 40, int(delta*1000), s])
                r = run_experiment("randomized_blocks", nb, 3, delta, 40, "adaptive", LearnerParams(), rng, pool_sd=pool)
                e, se, p = paired_pairs(r["d_hat"], r["nA"], 3)
                est.append(e); det += (p < .05 and e > 0)
            yield dict(setting=setting, sessions=nb*3, delta=delta, power=det/runs, estimate=np.mean(est))
    src.experiment.measure, src.adaptive.GRID = measure, grid

def target(runs=1000):
    for d in (0.3, 0.2, 0.15, 0.1, 0.05):
        for nb in (8, 12, 24, 36):
            for q in (10, 20, 40):
                est = []; se_ = []; tg = []; det = 0
                for s in range(runs):  # same seeds as design_grid.py
                    rng = np.random.default_rng([2026, nb, q, 20, int(round(d*1000)), s])
                    r = run_experiment("randomized_blocks", nb, 3, d, q, "adaptive", LearnerParams(), rng, pool_sd=2.0)
                    e, se, p = paired_pairs(r["d_hat"], r["nA"], 3)
                    est.append(e); se_.append(se); det += (p < .05 and e > 0)
                    tg.append(paired_pairs(r["d_true"], r["nA"], 3)[0])
                est, se_, g = np.array(est), np.array(se_), np.mean(tg)
                yield dict(sessions=nb*3, retest=q, delta=d, power=det/runs, estimate=est.mean(), target=g,
                           coverage_target=np.mean(np.abs(est-g) <= t.ppf(.975, nb//2-1)*se_))

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for key, fn, name in (("misspec", misspec, "misspecification.csv"), ("ceiling", ceiling, "ceiling.csv"),
                          ("target", target, "target_check.csv")):
        if which in (key, "all"):
            save(name, fn())
