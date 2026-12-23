
import sys
import numpy as np
from dataclasses import replace

if __package__:
    from . import estimate as _estimate
    sys.modules.setdefault("estimate", _estimate)
    from . import learner, schedules
    from .adaptive import run_retest
    from .estimate import rasch_p
else:
    import learner
    import schedules
    from adaptive import run_retest
    from estimate import rasch_p

def measure(theta_true, mode, n, pool, rng):
    if mode == "fixed":
        return run_retest(theta_true, pool, n, False, rng)
    elif mode == "adaptive":
        return run_retest(theta_true, pool, n, True, rng)
    elif mode == "proportion":
        # Select distinct random items from the pool.
        indices = rng.choice(len(pool), size=n, replace=False)
        difficulties = pool[indices]
        outcomes = [
            rng.random() < rasch_p(theta_true, b)
            for b in difficulties
        ]
        k = sum(outcomes)
        p_hat = (k + 0.5) / (n + 1)
        return float(np.log(p_hat / (1 - p_hat)))
    else:
        raise ValueError(
            "mode must be 'fixed', 'adaptive', or 'proportion'."
        )

def run_experiment(
    kind, n_blocks, block_len, delta,
    n_retest, mode, params, rng
):
    params = replace(
        params,
        effect={**params.effect, "attempt_first": delta}
    )
    A = "attempt_first"
    B = "none"
    schedule, block_index = schedules.make_schedule(
        kind, n_blocks, block_len, A, B, rng
    )
    theta0 = learner.draw_theta0(rng)
    trajectory = learner.simulate_course(schedule, params, theta0)
    pool = rng.normal(0, 1, 200)
    boundaries = np.arange(n_blocks + 1) * block_len
    true_theta = trajectory[boundaries]
    estimates = np.array([
        measure(theta, mode, n_retest, pool, rng)
        for theta in true_theta
    ])

    d_hat = np.diff(estimates)
    d_true = np.diff(true_theta)
    
    nA = []
    nB = []

    for j in range(n_blocks):
        block = schedule[j * block_len:(j + 1) * block_len]
        nA.append(block.count(A))
        nB.append(block.count(B))

    return {
        "d_hat": d_hat,
        "d_true": d_true,
        "nA": np.array(nA),
        "nB": np.array(nB),
        "j_index": np.arange(n_blocks)
    }
