import numpy as np
import pytest
from src.learner import (
    LearnerParams,
    draw_theta0,
    simulate_course
)

def test_forgetting_only():
    p = LearnerParams(
        forget=0.05,
        g0=0,
        carry=0,
        effect={
            "worked_solution": 0,
            "ai_tutor": 0
        }
    )
    schedule = ["worked_solution"] * 10
    theta = simulate_course(schedule, p, theta0=1.0)
    assert theta[-1] == pytest.approx(1.0 * (0.95 ** 10))

def test_ai_treatment_effect_adds():
    p = LearnerParams(
        forget=0,
        g0=0,
        carry=0,
        effect={
            "worked_solution": 0,
            "ai_tutor": 0.08
        }
    )
    schedule = ["ai_tutor"] * 5
    theta = simulate_course(schedule, p, theta0=1.0)
    assert theta[-1] == pytest.approx(1.0 + 5 * 0.08)

def test_worked_solution_has_no_incremental_effect():
    p = LearnerParams(
        forget=0,
        g0=0,
        carry=0,
        effect={
            "worked_solution": 0,
            "ai_tutor": 0.08
        }
    )
    schedule = ["worked_solution"] * 5
    theta = simulate_course(schedule, p, theta0=1.0)
    assert theta[-1] == pytest.approx(1.0)

def test_ai_carryover_into_worked_solution():
    p = LearnerParams(
        forget=0,
        g0=0,
        carry=0.3,
        effect={
            "worked_solution": 0,
            "ai_tutor": 0.08
        }
    )
    schedule = ["ai_tutor", "worked_solution"]
    theta = simulate_course(schedule, p, theta0=1.0)
    expected = 1.0 + 0.08 + (0.3 * 0.08)
    assert theta[2] == pytest.approx(expected)

def test_worked_solution_does_not_create_ai_carryover():
    p = LearnerParams(
        forget=0,
        g0=0,
        carry=0.3,
        effect={
            "worked_solution": 0,
            "ai_tutor": 0.08
        }
    )
    schedule = ["worked_solution", "ai_tutor"]
    theta = simulate_course(schedule, p, theta0=1.0)
    expected = 1.0 + 0.08
    assert theta[2] == pytest.approx(expected)

def test_both_protocols_produce_shared_baseline_learning():
    p = LearnerParams(
        forget=0,
        g0=0.10,
        lam=0.05,
        carry=0,
        effect={
            "worked_solution": 0,
            "ai_tutor": 0
        }
    )
    schedule_a = ["ai_tutor"]
    schedule_b = ["worked_solution"]
    theta_a = simulate_course(schedule_a, p, theta0=1.0)
    theta_b = simulate_course(schedule_b, p, theta0=1.0)
    assert theta_a[1] == pytest.approx(theta_b[1])

def test_reproducible():
    p = LearnerParams()
    schedule = [
        "ai_tutor",
        "worked_solution",
        "ai_tutor",
        "ai_tutor"
    ]
    rng1 = np.random.default_rng(42)
    theta0_1 = draw_theta0(rng1)
    result1 = simulate_course(schedule, p, theta0_1)
    rng2 = np.random.default_rng(42)
    theta0_2 = draw_theta0(rng2)
    result2 = simulate_course(schedule, p, theta0_2)
    assert np.array_equal(result1, result2)