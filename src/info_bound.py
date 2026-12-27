import numpy as np

def main():
    rng = np.random.default_rng(0)
    x = rng.normal(0, np.sqrt(2), 10**6)
    p = 1 / (1 + np.exp(-x))
    mean_info = (p * (1 - p)).mean()
    error_gain = 1 - np.sqrt(mean_info / 0.25)
    problem_reduction = 1 - mean_info / 0.25
    print("Mean information:", mean_info)
    print("Maximum error reduction:", error_gain)
    print("Equivalent problem reduction:", problem_reduction)

if __name__ == "__main__":
    main()