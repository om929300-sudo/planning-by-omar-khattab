# Forecast backtest method

Purpose: compare StatsForecast models with the current exponentially weighted daily rate without changing daily operations.

- Input: local branch-item daily demand after Free Product and Kit BOM decomposition. Never commit operational data.
- Library: StatsForecast 2.1.1, Apache-2.0.
- Baseline: exponentially weighted rate, 28-day half-life, recomputed on training data only.
- Candidate models: Naive, SeasonalNaive(7), SeasonalExponentialSmoothing(7), CrostonSBA, TSB, ADIDA.
- Rolling-origin evaluation: multiple cutoffs, 7-day horizon, no future leakage in sampling or training.
- Metrics: WAPE, Bias, and MAE overall and by fast/medium/slow demand speed.
- Proposed-quantity simulation keeps tiered coverage (4/5/7 days), variability safety capped at 25%, slow-item one-unit minimum, and a hard expiry cap overriding the minimum.
- Decision rule: shadow-run first; adopt by demand class only if improvement is consistent across windows and does not increase excess after the expiry cap.
