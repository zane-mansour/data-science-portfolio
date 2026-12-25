from math import ceil

import numpy as np
from scipy.stats import norm


def sample_size_proportion(baseline_rate, relative_lift, alpha=0.05, power=0.8):
    """Two-sided sample size per arm for a two-proportion test."""
    if not 0 < baseline_rate < 1:
        raise ValueError('baseline_rate must be between 0 and 1')
    if relative_lift <= 0:
        raise ValueError('relative_lift must be positive')
    p1 = baseline_rate
    p2 = baseline_rate * (1 + relative_lift)
    if p2 >= 1:
        raise ValueError('treatment rate must be below 1')
    z_alpha = norm.ppf(1 - alpha / 2)
    z_beta = norm.ppf(power)
    var1 = p1 * (1 - p1)
    var2 = p2 * (1 - p2)
    n = ((z_alpha * np.sqrt(2 * var1) + z_beta * np.sqrt(var1 + var2)) ** 2) / (p2 - p1) ** 2
    return int(ceil(n))
