import numpy as np
import pandas as pd
from scipy import stats


def simulate_ab_data(n_per_arm=5000, lift=0.5, pre_corr=0.8, baseline_mean=10.0, noise_sd=1.0, seed=42):
    """Generate a two-arm experiment with a correlated pre-period covariate."""
    rng = np.random.default_rng(seed)
    n = 2 * n_per_arm
    pre = rng.normal(0.0, 1.0, n)
    treatment = np.concatenate([np.zeros(n_per_arm), np.ones(n_per_arm)])
    noise = rng.normal(0.0, noise_sd, n)
    outcome = baseline_mean + lift * treatment + pre_corr * pre + noise
    return pd.DataFrame({
        'treatment': treatment.astype(int),
        'pre_experiment': pre,
        'outcome': outcome,
    })


def welch_ttest(control, treatment):
    """Welch two-sample t-test for treatment minus control."""
    a = np.asarray(control, dtype=float)
    b = np.asarray(treatment, dtype=float)
    if a.size < 2 or b.size < 2:
        raise ValueError('each group needs at least two observations')
    diff = b.mean() - a.mean()
    var_a = a.var(ddof=1)
    var_b = b.var(ddof=1)
    se = np.sqrt(var_a / a.size + var_b / b.size)
    if se == 0:
        return {'difference': diff, 'se': 0.0, 't_stat': np.inf if diff else 0.0, 'p_value': 0.0 if diff else 1.0, 'df': np.inf}
    t_stat = diff / se
    df = (var_a / a.size + var_b / b.size) ** 2 / (
        (var_a / a.size) ** 2 / (a.size - 1) + (var_b / b.size) ** 2 / (b.size - 1)
    )
    p_value = 2 * stats.t.sf(abs(t_stat), df)
    return {'difference': diff, 'se': se, 't_stat': t_stat, 'p_value': p_value, 'df': df}


def cuped_effect(treatment, outcome, pre_experiment):
    """CUPED-adjusted treatment estimate using a pre-experiment covariate."""
    t = np.asarray(treatment, dtype=int)
    y = np.asarray(outcome, dtype=float)
    x = np.asarray(pre_experiment, dtype=float)
    if len(t) != len(y) or len(t) != len(x):
        raise ValueError('all inputs must have the same length')
    theta = np.cov(y, x, ddof=1)[0, 1] / np.var(x, ddof=1)
    adjusted = y - theta * (x - x.mean())
    raw = welch_ttest(y[t == 0], y[t == 1])
    adj = welch_ttest(adjusted[t == 0], adjusted[t == 1])
    variance_reduction = 1.0 - np.var(adjusted, ddof=1) / np.var(y, ddof=1)
    return {
        'raw_effect': raw['difference'],
        'adjusted_effect': adj['difference'],
        'raw_se': raw['se'],
        'adjusted_se': adj['se'],
        'adjusted_p_value': adj['p_value'],
        'theta': theta,
        'variance_reduction': variance_reduction,
    }
