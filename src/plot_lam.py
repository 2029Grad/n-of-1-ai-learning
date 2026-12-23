import matplotlib.pyplot as plt
import numpy as np

from src.learner import LearnerParams, simulate_course

lambdas = [0, 0.05, 0.15]

plt.figure(figsize=(9, 5))

for lam in lambdas:
    p = LearnerParams(lam=lam)
    schedule = ["none"] * 24

    theta = simulate_course(schedule, p, theta0=0)

    plt.plot(range(25), theta, label=f"lambda = {lam}")

plt.xlabel("Session")
plt.ylabel("Theta (logits)")
plt.title("Learning Trajectories with Different Lambda Values")
plt.legend()
plt.grid(True)

plt.savefig("results/sim_lam.png", dpi=300)
plt.show()