
import numpy as np
from scipy.stats import t, norm, ttest_ind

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
