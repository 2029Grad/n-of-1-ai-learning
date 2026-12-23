import matplotlib.pyplot as plt

from src.learner import LearnerParams, simulate_course

carries = [0, 0.3, 0.6]
schedule = []

for block in range(6):
    protocol = "attempt_first" if block % 2 == 0 else "none"
    schedule += [protocol] * 4

plt.figure(figsize=(9, 5))

for carry in carries:
    p = LearnerParams(carry=carry)

    theta = simulate_course(schedule, p, theta0=0)

    plt.plot(range(25), theta, label=f"carry = {carry}")

plt.xlabel("Session")
plt.ylabel("Theta (logits)")
plt.title("Learning Trajectories with Different Carryover Values")
plt.legend()
plt.grid(True)
plt.savefig("results/sim_carry.png", dpi=300)
plt.show()