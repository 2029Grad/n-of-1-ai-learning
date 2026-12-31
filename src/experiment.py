
import sys
import numpy as np
from dataclasses import replace

if __package__:
    from . import estimate as _estimate
    sys.modules.setdefault("estimate", _estimate)
    from . import learner, schedules
    from .adaptive import run_retest, run_retest_fast
    from .estimate import rasch_p
else:
    import learner
    import schedules
    from adaptive import run_retest, run_retest_fast
    from estimate import rasch_p

def measure(theta_true, mode, n, pool, rng):
    if mode == "fixed":
        return run_retest(theta_true, pool, n, False, rng)
    elif mode == "adaptive":
        return run_retest_fast(theta_true, pool, n, rng)
    elif mode == "proportion":
        indices = rng.choice(len(pool), size=n, replace=False)
        difficulties = pool[indices]
        outcomes = np.array([
            rng.random() < rasch_p(theta_true, b)
            for b in difficulties
        ], dtype=float)
        # Estimate ability using the actual item difficulties.
        from scipy.optimize import minimize_scalar

        def negative_log_likelihood(theta):
            probabilities = np.array([
                rasch_p(theta, b) for b in difficulties
            ])
            probabilities = np.clip(probabilities, 1e-10, 1 - 1e-10)
            return -np.sum(
                outcomes * np.log(probabilities)
                + (1 - outcomes) * np.log(1 - probabilities)
            )
        result = minimize_scalar(
            negative_log_likelihood,
            bounds=(-4, 4),
            method="bounded",
        )
        return float(result.x)
    else:
        raise ValueError(
            "mode must be 'fixed', 'adaptive', or 'proportion'."
        )


def run_experiment(kind,n_blocks,block_len,delta,n_retest,mode,params,rng,pool_sd=2.0):
    # Protocol A is AI tutoring; Protocol B is worked-solution study.
    # Delta is the incremental effect of AI tutoring only.
    params = replace(
        params,
        effect={
            **params.effect,
            "ai_tutor": delta,
            "worked_solution": 0.0
        }
    )
    A = "ai_tutor"
    B = "worked_solution"
    schedule, block_index = schedules.make_schedule(
        kind, n_blocks, block_len, A, B, rng
    )
    theta0 = learner.draw_theta0(rng)
    trajectory = learner.simulate_course(schedule, params, theta0)
    pool = rng.normal(0, pool_sd, 200)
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
        block = schedule[
            j * block_len:(j + 1) * block_len
        ]
        nA.append(block.count(A))
        nB.append(block.count(B))
    return {
        "theta_hat": estimates,
        "d_hat": d_hat,
        "d_true": d_true,
        "nA": np.array(nA),
        "nB": np.array(nB),
        "j_index": np.arange(n_blocks),
        "schedule": schedule,
    }