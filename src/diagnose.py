import numpy as np
try:
    from . import analyze, experiment, learner, schedules
except ImportError:
    import analyze
    import experiment
    import learner
    import schedules

SEED = 2026
N_LEARNERS = 200
N_BLOCKS = 12
BLOCK_LEN = 3
N_RETEST = 20
POOL_SIZE = 200
DELTAS = [0.1, 0.5, 1.0]

def diagnose_delta(delta):
    rng = np.random.default_rng(
        np.random.SeedSequence([
            SEED,
            int(round(delta * 1000))
        ])
    )
    params = learner.LearnerParams(
        effect={
            "none": 0.0,
            "attempt_first": delta,
            "ai_first": 0.03,
        }
    )
    final_skills = []
    estimated_effects = []
    all_estimates = []
    pool_ceiling_exceedances = 0
    for _ in range(N_LEARNERS):
        # Generate the same schedule used by the experiment.
        schedule, _ = schedules.make_schedule(
            kind="randomized_blocks",
            n_blocks=N_BLOCKS,
            block_len=BLOCK_LEN,
            A="attempt_first",
            B="none",
            rng=rng,
        )
        # Simulate the learner's true ability trajectory.
        theta0 = learner.draw_theta0(rng)
        trajectory = learner.simulate_course(
            schedule,
            params,
            theta0,
        )
        final_skills.append(trajectory[-1])
        # Generate the same 200-item pool as experiment.py.
        pool = rng.normal(0, 1, POOL_SIZE)
        if trajectory[-1] > np.max(pool):
            pool_ceiling_exceedances += 1
        # Measure ability at every block boundary.
        boundaries = np.arange(N_BLOCKS + 1) * BLOCK_LEN
        true_theta = trajectory[boundaries]
        estimates = np.array([
            experiment.measure(
                theta,
                "adaptive",
                N_RETEST,
                pool,
                rng,
            )
            for theta in true_theta
        ])
        all_estimates.extend(estimates)
        # Calculate estimated treatment effect using existing OLS.
        d_hat = np.diff(estimates)
        nA = []
        for j in range(N_BLOCKS):
            block = schedule[
                j * BLOCK_LEN:(j + 1) * BLOCK_LEN
            ]
            nA.append(block.count("attempt_first"))
        try:
            effect, standard_error, p_value = analyze.trend_ols(
                d_hat,
                np.array(nA),
                np.arange(N_BLOCKS),
            )

            if np.isfinite(effect):
                estimated_effects.append(effect)

        except (ValueError, np.linalg.LinAlgError):
            continue
    all_estimates = np.array(all_estimates)
    mean_final_skill = np.mean(final_skills)
    edge_fraction = np.mean(all_estimates >= 3.9)
    mean_estimated_effect = (
        np.mean(estimated_effects)
        if estimated_effects
        else float("nan")
    )
    pool_exceedance_fraction = (
        pool_ceiling_exceedances / N_LEARNERS
    )
    print(f"\nTRUE DELTA: {delta}")
    print(f"Mean final true skill: {mean_final_skill:.3f}")
    print(f"Fraction of estimates >= 3.9: {edge_fraction:.3f}")
    print(
        f"Mean estimated OLS effect: "
        f"{mean_estimated_effect:.3f}"
    )
    print(
        f"Fraction final skill above hardest pool item: "
        f"{pool_exceedance_fraction:.3f}"
    )
    print(f"Valid OLS estimates: {len(estimated_effects)}")

def main():
    print("MEASUREMENT CEILING DIAGNOSTIC")
    print(f"Learners per effect size: {N_LEARNERS}")
    print(f"Blocks: {N_BLOCKS}")
    print(f"Retest problems per checkpoint: {N_RETEST}")
    for delta in DELTAS:
        diagnose_delta(delta)

if __name__ == "__main__":
    main()