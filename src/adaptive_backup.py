
import numpy as np
from estimate import GRID, rasch_p

def pick_next(theta_hat, pool, used):
    candidates = [i for i in range(len(pool)) if i not in used]
    return min(candidates, key=lambda i: abs(pool[i] - theta_hat))

def run_retest(theta_true, pool, n, adaptive, rng, prior_sd=1.5):
    used = set()
    theta_hat = 0.0
    # Start with the prior contribution to the log-likelihood.
    log_likelihood = np.zeros(len(GRID), dtype=float)
    if prior_sd is not None:
        log_likelihood -= 0.5 * (GRID / prior_sd) ** 2
    for _ in range(n):
        if adaptive:
            i = pick_next(theta_hat, pool, used)
        else:
            candidates = [
                j for j in range(len(pool)) if j not in used
            ]
            i = int(rng.choice(candidates))
        used.add(i)
        b = pool[i]
        y = rng.random() < rasch_p(theta_true, b)
        # Incrementally add this item's Rasch log-likelihood.
        x = GRID - b
        if y:
            log_likelihood += -np.logaddexp(0.0, -x)
        else:
            log_likelihood += -np.logaddexp(0.0, x)
        theta_hat = float(GRID[np.argmax(log_likelihood)])
    return theta_hat

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    pool = rng.normal(0, 1, 200)
    errs = {True: [], False: []}

    for _ in range(300):
        th = rng.normal(0, 1)

        for mode in (True, False):
            errs[mode].append(
                abs(run_retest(th, pool, 20, mode, rng) - th)
            )

    print("mean error, adaptive:", round(np.mean(errs[True]), 3))
    print("mean error, random  :", round(np.mean(errs[False]), 3))
