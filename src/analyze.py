
import numpy as np
from scipy.stats import t, norm, ttest_ind, ttest_1samp

def _design_matrix(d_hat, nA, j):
    y = np.asarray(d_hat, dtype=float)
    nA = np.asarray(nA, dtype=float)
    j = np.asarray(j, dtype=float)
    if not (len(y) == len(nA) == len(j)):
        raise ValueError("d_hat, nA, and j must have equal lengths.")
    if len(y) <= 3:
        raise ValueError("At least 4 blocks are needed.")
    if not (np.all(np.isfinite(y)) and
            np.all(np.isfinite(nA)) and
            np.all(np.isfinite(j))):
        raise ValueError("Inputs must contain only finite values.")
    X = np.column_stack([np.ones(len(y)), j, nA])
    if np.linalg.matrix_rank(X) < 3:
        raise ValueError(
            "Design matrix is rank deficient. "
            "The time and treatment columns must not be perfectly collinear."
        )
    return y, X

def naive_test(d_hat, nA, block_len):
    y = np.asarray(d_hat, dtype=float)
    nA = np.asarray(nA, dtype=float)
    if len(y) != len(nA):
        raise ValueError("d_hat and nA must have equal lengths.")
    is_A = nA > block_len / 2
    is_B = nA < block_len / 2
    if not np.any(is_A) or not np.any(is_B):
        raise ValueError("Need at least one A block and one B block.")
    difference = (
        np.mean(y[is_A]) - np.mean(y[is_B])
    ) / block_len
    result = ttest_ind(y[is_A], y[is_B], equal_var=False)
    return float(difference), float(result.pvalue)

def trend_ols(d_hat, nA, j):
    y, X = _design_matrix(d_hat, nA, j)
    xtx = X.T @ X
    beta = np.linalg.solve(xtx, X.T @ y)
    residuals = y - X @ beta
    df = len(y) - 3
    sigma2 = np.sum(residuals ** 2) / df
    covariance = np.linalg.inv(xtx)
    se = np.sqrt(sigma2 * covariance[2, 2])
    if se == 0:
        raise ValueError("Standard error is zero; t-statistic is undefined.")
    statistic = beta[2] / se
    p_value = 2 * t.sf(abs(statistic), df=df)
    return float(beta[2]), float(se), float(p_value)

def bayes(d_hat, nA, j, tau=0.25):
    if tau <= 0:
        raise ValueError("tau must be positive.")
    y, X = _design_matrix(d_hat, nA, j)
    xtx = X.T @ X
    beta_ols = np.linalg.solve(xtx, X.T @ y)
    residuals = y - X @ beta_ols
    sigma2 = np.sum(residuals ** 2) / (len(y) - 3)
    if sigma2 <= 0:
        raise ValueError("Residual variance must be positive.")
    posterior_cov = np.linalg.inv(
        xtx / sigma2 + np.eye(3) / tau**2
    )
    posterior_mean = posterior_cov @ (X.T @ y / sigma2)
    effect_mean = posterior_mean[2]
    effect_sd = np.sqrt(posterior_cov[2, 2])
    p_pos = norm.cdf(effect_mean / effect_sd)
    return (
        float(effect_mean),
        float(effect_sd),
        float(p_pos)
    )

def levels_ols(theta_hat, nA, block_len):
    y = np.asarray(theta_hat, dtype=float)
    nA = np.asarray(nA, dtype=float)
    if len(y) != len(nA) + 1:
        raise ValueError("theta_hat must have one more value than nA.")
    if len(y) <= 3:
        raise ValueError("At least 4 checkpoints are needed.")
    if not np.all(np.isfinite(y)) or not np.all(np.isfinite(nA)):
        raise ValueError("Inputs must be finite.")
    if np.any(nA < 0) or np.any(nA > block_len):
        raise ValueError("Invalid A-session counts.")
    j = np.arange(len(y))
    cumA = np.concatenate(([0.0], np.cumsum(nA)))
    X = np.column_stack([np.ones(len(y)), j, cumA])
    if np.linalg.matrix_rank(X) < 3:
        raise ValueError("Design matrix is rank deficient.")
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    residuals = y - X @ beta
    df = len(y) - 3
    sigma2 = np.sum(residuals ** 2) / df
    covariance = np.linalg.inv(X.T @ X)
    se = np.sqrt(sigma2 * covariance[2, 2])
    if se == 0:
        raise ValueError("Standard error is zero.")
    statistic = beta[2] / se
    p_value = 2 * t.sf(abs(statistic), df)
    return float(beta[2]), float(se), float(p_value)

def paired_pairs(d_hat, nA, block_len):
    y = np.asarray(d_hat, dtype=float)
    nA = np.asarray(nA, dtype=float)
    if len(y) != len(nA):
        raise ValueError("d_hat and nA must have equal lengths.")
    if len(y) < 4 or len(y) % 2 != 0:
        raise ValueError("Need an even number of at least 4 blocks.")
    if not np.all(np.isfinite(y)) or not np.all(np.isfinite(nA)):
        raise ValueError("Inputs must be finite.")
    pair_differences = []
    for i in range(0, len(y), 2):
        first_A = nA[i] == block_len
        second_A = nA[i + 1] == block_len
        first_B = nA[i] == 0
        second_B = nA[i + 1] == 0
        if not ((first_A and second_B) or (first_B and second_A)):
            raise ValueError(
                "Each pair must contain one full A block and one full B block."
            )
        if first_A:
            gain_A, gain_B = y[i], y[i + 1]
        else:
            gain_A, gain_B = y[i + 1], y[i]

        pair_differences.append(
            (gain_A - gain_B) / block_len
        )
    pair_differences = np.asarray(pair_differences)
    if len(pair_differences) < 2:
        raise ValueError("Need at least two block pairs.")
    result = ttest_1samp(pair_differences, popmean=0.0)
    effect = np.mean(pair_differences)
    se = np.std(pair_differences, ddof=1) / np.sqrt(len(pair_differences))
    return float(effect), float(se), float(result.pvalue)


def model_based(theta_hat, schedule, block_len, params):
    y = np.asarray(theta_hat, dtype=float)
    schedule = list(schedule)
    if block_len <= 0:
        raise ValueError("block_len must be positive.")

    if len(schedule) == 0 or len(schedule) % block_len != 0:
        raise ValueError("Schedule length must be divisible by block_len.")

    if len(y) != len(schedule) // block_len + 1:
        raise ValueError(
            "theta_hat must contain one more value than the number of blocks."
        )
    if not np.all(np.isfinite(y)):
        raise ValueError("theta_hat must contain only finite values.")
    if not set(schedule).issubset({"ai_tutor", "worked_solution"}):
        raise ValueError("Schedule contains an unknown protocol.")
    if len(y) < 4:
        raise ValueError("At least 3 blocks are needed.")
    # Calculate the baseline trajectory for theta0 = 0 and delta = 0.
    baseline = [0.0]
    # Calculate the effect of initial skill after forgetting.
    initial_skill_weight = [1.0]
    # Calculate accumulated AI exposure, including carryover.
    ai_exposure = [0.0]
    previous_is_ai = False
    for s, protocol in enumerate(schedule):
        baseline_next = (
            baseline[-1] * (1 - params.forget)
            + params.g0 * np.exp(-params.lam * s)
        )
        baseline.append(baseline_next)
        initial_next = (
            initial_skill_weight[-1] * (1 - params.forget)
        )
        initial_skill_weight.append(initial_next)
        current_is_ai = protocol == "ai_tutor"
        exposure_next = (
            ai_exposure[-1] * (1 - params.forget)
            + float(current_is_ai)
            + params.carry * float(previous_is_ai)
        )
        ai_exposure.append(exposure_next)
        previous_is_ai = current_is_ai
    # Keep only the values at retest checkpoints.
    boundaries = np.arange(len(y)) * block_len
    baseline_at_checkpoints = np.asarray(baseline)[boundaries]
    initial_at_checkpoints = np.asarray(
        initial_skill_weight
    )[boundaries]
    exposure_at_checkpoints = np.asarray(
        ai_exposure
    )[boundaries]
    # Remove the known shared baseline learning.
    adjusted_y = y - baseline_at_checkpoints
    # Estimate starting skill and incremental AI effect together.
    X = np.column_stack([
        initial_at_checkpoints,
        exposure_at_checkpoints
    ])
    if np.linalg.matrix_rank(X) < 2:
        raise ValueError("The schedule cannot identify the AI effect.")
    beta, _, _, _ = np.linalg.lstsq(X, adjusted_y, rcond=None)
    residuals = adjusted_y - X @ beta
    df = len(y) - 2
    if df <= 0:
        raise ValueError("Not enough checkpoints to estimate uncertainty.")
    sigma2 = np.sum(residuals ** 2) / df
    covariance = sigma2 * np.linalg.inv(X.T @ X)
    effect = float(beta[1])
    standard_error = float(np.sqrt(covariance[1, 1]))
    if standard_error <= 0 or not np.isfinite(standard_error):
        raise ValueError("Invalid standard error.")
    statistic = effect / standard_error
    p_value = 2 * t.sf(abs(statistic), df=df)
    return effect, standard_error, float(p_value)


if __name__ == "__main__":
    rng = np.random.default_rng(2026)
    block_len = 3
    n_blocks = 12
    n_repeats = 500
    true_effect = 0.1
    naive_estimates = []
    ols_estimates = []
    bayes_estimates = []
    for _ in range(n_repeats):
        j = np.arange(n_blocks)
        nA = rng.choice([0, block_len], size=n_blocks)
        d_hat = (
            0.02
            + true_effect * nA
            + rng.normal(0, 0.3, size=n_blocks)
        )
        try:
            naive_est, _ = naive_test(d_hat, nA, block_len)
            ols_est, _, _ = trend_ols(d_hat, nA, j)
            bayes_est, _, _ = bayes(d_hat, nA, j)
        except ValueError:
            continue
        naive_estimates.append(naive_est)
        ols_estimates.append(ols_est)
        bayes_estimates.append(bayes_est)
        
    print("Valid repetitions:", len(naive_estimates))
    print("True effect:", true_effect)
    print("Naive mean:", np.mean(naive_estimates))
    print("OLS mean:", np.mean(ols_estimates))
    print("Bayesian mean:", np.mean(bayes_estimates))