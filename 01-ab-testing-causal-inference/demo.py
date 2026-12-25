from abtest.design import sample_size_proportion
from abtest.inference import cuped_effect, simulate_ab_data


if __name__ == '__main__':
    n = sample_size_proportion(0.10, 0.05)
    print(f'Sample size per arm for 10% baseline, 5% relative lift: {n:,}')
    df = simulate_ab_data(n_per_arm=5000, lift=0.5, pre_corr=0.8, seed=42)
    result = cuped_effect(df['treatment'], df['outcome'], df['pre_experiment'])
    print('Synthetic experiment (5,000 users/arm, true lift 0.50):')
    print(f"  Raw effect:       {result['raw_effect']:.4f} (SE {result['raw_se']:.4f})")
    print(f"  CUPED effect:     {result['adjusted_effect']:.4f} (SE {result['adjusted_se']:.4f})")
    print(f"  Variance reduction: {result['variance_reduction']:.1%}")
