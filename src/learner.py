"""Single-learner learning and forgetting model.

LearnerParams controls how a learner's latent skill changes during a course.
Each learner starts with their own theta0, sampled from N(0, 1).
"""

from dataclasses import dataclass, field

import numpy as np


@dataclass
class LearnerParams:
    """Parameters for one learner's session-by-session skill updates.

    forget: Fraction of current skill forgotten after each session.
    g0: Baseline skill gain at session 0, before learning-curve decay.
    lam: Exponential decay rate for baseline gains as sessions progress.
    carry: Fraction of the previous session's protocol effect carried into
        the current session.
    effect: Additional skill gain for each protocol. "none" is the baseline
        condition; "attempt_first" and "ai_first" are the two AI-use methods.
    """

    forget: float = 0.05
    g0: float = 0.10
    lam: float = 0.05
    carry: float = 0.3
    effect: dict = field(default_factory=lambda: {
        "none": 0.0,
        "attempt_first": 0.08,
        "ai_first": 0.03,
    })


def draw_theta0(rng=None):
    """Draw one learner's initial skill theta0 from N(0, 1).

    rng: Optional NumPy random generator. If omitted, a new default generator
        is used. Call this once per learner so each learner gets an initial
        skill draw.
    """
    if rng is None:
        rng = np.random.default_rng()
    return float(rng.normal(0, 1))


def step(theta, protocol, prev_protocol, s, p):
    """Update skill after one session.

    theta: Skill immediately before this session.
    protocol: Protocol used in this session ("none", "attempt_first", or
        "ai_first").
    prev_protocol: Protocol used in the previous session. Use "none" for
        session 0, meaning there is no previous protocol effect.
    s: Zero-based session number, used to decay the baseline learning gain.
    p: LearnerParams instance containing forgetting, growth, carryover, and
        protocol-effect parameters.

    Returns the updated skill after forgetting, baseline growth, the current
    protocol effect, and the previous protocol's carryover effect.
    """
    theta = theta * (1 - p.forget)
    theta += p.g0 * np.exp(-p.lam * s)
    theta += p.effect[protocol]
    theta += p.carry * p.effect[prev_protocol]
    return theta


def simulate_course(schedule, p, theta0):
    """Simulate one learner through a sequence of protocol sessions.

    schedule: List of protocol names, one per session, in chronological order.
        This is the first item returned by schedules.make_schedule().
    p: LearnerParams instance used for every session.
    theta0: Learner's initial skill, normally drawn once with draw_theta0().

    Returns a NumPy array of skill values. The first value is theta0, followed
    by the skill after each session, so its length is len(schedule) + 1.
    """
    history = [theta0]
    prev_protocol = "none"

    for s, protocol in enumerate(schedule):
        theta = step(history[-1], protocol, prev_protocol, s, p)
        history.append(theta)
        prev_protocol = protocol

    return np.array(history, dtype=float)


if __name__ == "__main__":
    p = LearnerParams()
    rng = np.random.default_rng(42)
    theta0 = draw_theta0(rng)
    n_sessions = 30

    print("Initial theta:", round(theta0, 3))
    for protocol in ("none", "attempt_first", "ai_first"):
        schedule = [protocol] * n_sessions
        trajectory = simulate_course(schedule, p, theta0)
        print(
            protocol,
            "trajectory:",
            np.round(trajectory, 3).tolist(),
        )
        print("final theta:", round(float(trajectory[-1]), 3))

    final = {
        protocol: simulate_course([protocol] * n_sessions, p, theta0)[-1]
        for protocol in ("none", "attempt_first", "ai_first")
    }
    assert final["attempt_first"] > final["ai_first"] > final["none"]
    print("Ordering check passed: attempt_first > ai_first > none")
