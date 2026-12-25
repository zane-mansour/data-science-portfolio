# A/B Testing & Causal Inference

A compact Python toolkit for designing and analyzing online experiments with variance reduction.

## What is included

- **Experiment sizing** — two-sided two-proportion sample size for a baseline conversion rate and relative lift.
- **Welch's t-test** — treatment-versus-control inference without assuming equal variances.
- **CUPED** — uses a pre-experiment covariate to reduce variance and sharpen treatment estimates.
- **Synthetic data generator** — reproduces a correlated pre/post experiment and reports both raw and CUPED estimates.
- **Unit tests** — standard-library `unittest` suite covering design and inference behavior.

## Demo results

Running `python demo.py` produced:

- Sample size per arm for a 10% baseline conversion rate and 5% relative lift: **56,886**.
- Synthetic experiment with 5,000 users per arm and a true lift of 0.50:
  - Raw effect: **0.5736** (SE 0.0256)
  - CUPED effect: **0.5584** (SE 0.0200)
  - Variance reduction from CUPED: **36.9%**

These are synthetic data results designed to exercise the methods, not a claim about a production experiment.

## Run it

```bash
pip install -r requirements.txt
python demo.py
python -m unittest discover -s tests -v
```

## Files

- `abtest/design.py` — sample-size calculation.
- `abtest/inference.py` — simulation, Welch's t-test, and CUPED.
- `tests/` — unit tests.
- `demo.py` — reproducible example output.
