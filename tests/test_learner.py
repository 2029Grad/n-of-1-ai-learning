
import numpy as np
import pytest
from src.learner import LearnerParams, draw_theta0, simulate_course

def test_forgetting_only():
    p = LearnerParams(
        forget=0.05,
        g0=0,
        carry=0,
        effect={
            "none": 0,
            "attempt_first": 0,
            "ai_first": 0
        }
    )
    schedule = ["none"] * 10
    theta = simulate_course(schedule, p, theta0=1.0)
    assert theta[-1] == pytest.approx(1.0 * (0.95 ** 10), abs=1e-6)

def test_effect_adds():
    p = LearnerParams(
        forget=0,
        g0=0,
        carry=0
    )
    theta0 = 1.0
    schedule = ["attempt_first"] * 5
    theta = simulate_course(schedule, p, theta0)
    assert theta[-1] == pytest.approx(theta0 + 5 * 0.08, abs=1e-6)

def test_carryover():
    p = LearnerParams(
        forget=0,
        g0=0,
        carry=0.3
    )
    theta0 = 1.0
    schedule = ["attempt_first", "none"]
    theta = simulate_course(schedule, p, theta0)
    expected = theta0 + 0.08 + 0.3 * 0.08
    assert theta[2] == pytest.approx(expected, abs=1e-6)

def test_reproducible():
    p = LearnerParams()
    schedule = [
        "attempt_first",
        "none",
        "ai_first",
        "attempt_first"
    ]
    rng1 = np.random.default_rng(42)
    theta0_1 = draw_theta0(rng1)
    result1 = simulate_course(schedule, p, theta0_1)
    rng2 = np.random.default_rng(42)
    theta0_2 = draw_theta0(rng2)
    result2 = simulate_course(schedule, p, theta0_2)
    assert np.array_equal(result1, result2)
