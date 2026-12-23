import numpy as np
from math import exp
from dataclasses import dataclass, field

"""
Calibration:
With g0=0.10, lambda=0.05, and forgetting=0.05,
24 sessions of none produce approximately 0.749 logits
of total learning. This falls within the target range
of 0.5-1.0 logits, so g0 remains 0.10.
"""

@dataclass
class LearnerParams:
    
    forget: float = 0.05
    g0: float = 0.10
    lam: float = 0.05
    carry: float = 0.3

    effect: dict = field(default_factory=lambda: {
        "none": 0.0,
        "attempt_first": 0.08,
        "ai_first": 0.03
    })

def draw_theta0(rng):
    return rng.normal(0, 1)

def step(theta, protocol, prev_protocol, s, p):
    theta = theta * (1 - p.forget)
    theta += p.g0 * exp(-p.lam * s)
    theta += p.effect[protocol]
    theta += p.carry * p.effect[prev_protocol]
    return theta

def simulate_course(schedule, p, theta0):
    history = [theta0]
    prev_protocol = "none"
    for s, protocol in enumerate(schedule):
        theta = step(
            theta=history[-1],
            protocol=protocol,
            prev_protocol=prev_protocol,
            s=s,
            p=p
        )
        history.append(theta)
        prev_protocol = protocol
    return np.array(history)

def block_gains(theta_traj, block_len):
    return [
        theta_traj[(j + 1) * block_len] - theta_traj[j * block_len]
        for j in range((len(theta_traj) - 1) // block_len)
    ]

if __name__ == "__main__":
    p = LearnerParams()
    rng = np.random.default_rng(42)
    theta0 = draw_theta0(rng)
    n_sessions = 30
    protocols = ["none", "attempt_first", "ai_first"]
    results = {}
    for protocol in protocols:
        schedule = [protocol] * n_sessions
        trajectory = simulate_course(schedule, p, theta0)
        results[protocol] = trajectory
        print("\nProtocol:", protocol)
        print("Trajectory:", np.round(trajectory, 3))
        print("Final theta:", round(float(trajectory[-1]), 3))
    assert (
        results["attempt_first"][-1]
        > results["ai_first"][-1]
        > results["none"][-1]
    )
