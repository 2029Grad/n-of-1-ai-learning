
import numpy as np

from src.learner import LearnerParams
from src.experiment import run_experiment


def test_measurement_bias():
    modes = ["fixed", "adaptive", "proportion"]

    seed_sequences = np.random.SeedSequence(20261223).spawn(3)

    for mode, seed in zip(modes, seed_sequences):
        rng = np.random.default_rng(seed)
        errors = []

        for _ in range(100):
            result = run_experiment(
                kind="randomized_blocks",
                n_blocks=8,
                block_len=3,
                delta=0.08,
                n_retest=100,
                mode=mode,
                params=LearnerParams(),
                rng=rng
            )

            errors.extend(result["d_hat"] - result["d_true"])

        mean_bias = float(np.mean(errors))

        print(f"{mode}: mean bias = {mean_bias:.5f}")

        assert abs(mean_bias) < 0.05, (
            f"{mode} failed bias test: {mean_bias:.5f}"
        )

def test_experiment_uses_new_protocols():
    rng = np.random.default_rng(123)
    result = run_experiment(
        kind="randomized_blocks",
        n_blocks=8,
        block_len=3,
        delta=0.08,
        n_retest=20,
        mode="adaptive",
        params=LearnerParams(),
        rng=rng
    )
    # The experiment must use only the revised protocol names.
    assert set(result["schedule"]) == {
        "ai_tutor",
        "worked_solution"
    }
    # Every block must contain exactly block_len sessions.
    assert np.all(
        result["nA"] + result["nB"] == 3
    )
    # Randomized-block schedules contain one full A and one full B
    # block in every pair.
    assert np.all(
        np.sort(result["nA"].reshape(-1, 2), axis=1) == [0, 3]
    )