# Data Science & Machine Learning Portfolio

Self-contained projects covering experimentation, marketing measurement, LLM evaluation, analytics engineering, recommendation ranking, and responsible AI. Each project includes runnable Python or SQL code, unit tests, and a reproducible demo using synthetic data.

## Projects

| Project | Focus | Key result |
|---|---|---|
| [A/B Testing & Causal Inference](./01-ab-testing-causal-inference) | Experiment sizing, Welch inference, CUPED variance reduction | CUPED reduced variance by 36.9% and cut the standard error from 0.0256 to 0.0200 in the synthetic demo |
| [Marketing Mix & Incrementality](./02-marketing-mix-incrementality) | Adstock, media-mix modeling, geo-experiment difference-in-differences | MMM R² = 0.984; geo lift estimate 8.71 with a 95% bootstrap interval of 8.01–9.47 |
| [LLM Evaluation & Guardrail Harness](./03-llm-evaluation-harness) | Exact/numeric matching, required/forbidden keywords, tool-call health | Strong mock model: 100% pass; weak model: 66.7% pass with a 33.3% forbidden-hit rate |
| [Analytics Engineering Pipeline](./04-analytics-engineering-pipeline) | Layered SQL models, dimensional modeling, data-quality tests | 120 customers, 408 completed orders, 5/5 quality tests passing |
| [Recommendation Ranking](./05-recommendation-ranking) | Implicit ALS, ranking metrics, popularity baseline | ALS recall@10 = 0.1700 vs. 0.1467 for popularity |
| [Responsible AI Fairness Audit](./06-responsible-ai-fairness) | Fairness metrics and group-threshold mitigation | Equal-opportunity gap reduced from 0.450 to 0.000 on the synthetic audit |

## Running the projects

Each project has its own README and test command. Most use only Python plus NumPy/SciPy; the analytics pipeline uses SQLite from the standard library.

```bash
cd 01-ab-testing-causal-inference
python -m unittest discover -s tests -v
python demo.py
```

## Notes

- All demo results are generated from synthetic data for reproducibility and are not claims about production systems.
- The code is organized for readability and testing rather than as production infrastructure.
