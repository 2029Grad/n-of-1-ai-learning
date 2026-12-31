import numpy as np
from src.learner import LearnerParams, simulate_course
from src.analyze import model_based

def test_model_based_recovers_ai_effect():
    rng = np.random.default_rng(2026)
    params = LearnerParams(
        forget=0.05,
        g0=0.10,
        lam=0.05,
        carry=0.3,
        effect={
            "worked_solution": 0.0,
            "ai_tutor": 0.12
        }
    )
    # Four randomized pairs of AI and worked-solution blocks.
    schedule = (
        ["ai_tutor"] * 3
        + ["worked_solution"] * 3
        + ["worked_solution"] * 3
        + ["ai_tutor"] * 3
        + ["ai_tutor"] * 3
        + ["worked_solution"] * 3
        + ["worked_solution"] * 3
        + ["ai_tutor"] * 3
    )
    trajectory = simulate_course(
        schedule=schedule,
        p=params,
        theta0=0.7
    )
    boundaries = np.arange(9) * 3
    true_checkpoints = trajectory[boundaries]
    # Add realistic checkpoint measurement noise.
    observed_checkpoints = (
        true_checkpoints
        + rng.normal(0, 0.02, size=len(true_checkpoints))
    )
    estimate, standard_error, p_value = model_based(
        theta_hat=observed_checkpoints,
        schedule=schedule,
        block_len=3,
        params=params
    )
    print("True effect: 0.12")
    print("Estimated effect:", estimate)
    print("Standard error:", standard_error)
    print("P-value:", p_value)
    assert abs(estimate - 0.12) < 0.03
    assert standard_error > 0
    assert 0 <= p_value <= 1

def test_model_based_rejects_unknown_protocol():
    params = LearnerParams()
    with np.testing.assert_raises(ValueError):
        model_based(
            theta_hat=np.array([0.1, 0.2, 0.3, 0.4]),
            schedule=["ai_tutor", "unknown", "worked_solution"],
            block_len=1,
            params=params
        )