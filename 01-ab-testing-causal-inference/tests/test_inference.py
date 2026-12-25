import unittest

import pandas as pd

from abtest.inference import cuped_effect, simulate_ab_data, welch_ttest


class TestInference(unittest.TestCase):
    def test_welch_detects_clear_difference(self):
        control = [10.0, 11.0, 9.0, 10.5, 9.5]
        treatment = [12.0, 13.0, 11.0, 12.5, 11.5]
        result = welch_ttest(control, treatment)
        self.assertAlmostEqual(result['difference'], 2.0)
        self.assertLess(result['p_value'], 0.05)

    def test_cuped_recovers_known_lift(self):
        df = simulate_ab_data(n_per_arm=5000, lift=0.5, pre_corr=0.8, seed=42)
        result = cuped_effect(df['treatment'], df['outcome'], df['pre_experiment'])
        self.assertAlmostEqual(result['adjusted_effect'], 0.5, delta=0.1)
        self.assertAlmostEqual(result['raw_effect'], 0.5, delta=0.15)

    def test_cuped_reduces_variance(self):
        df = simulate_ab_data(n_per_arm=5000, lift=0.5, pre_corr=0.8, seed=42)
        result = cuped_effect(df['treatment'], df['outcome'], df['pre_experiment'])
        self.assertGreater(result['variance_reduction'], 0.3)
        self.assertLess(result['adjusted_se'], result['raw_se'])


if __name__ == '__main__':
    unittest.main()
