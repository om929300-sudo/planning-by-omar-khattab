"""Generic rolling-origin forecast backtest runner.

Expected local CSV columns: unique_id, ds, y, speed.
No operational data is included in this repository.
"""
import pandas as pd
from statsforecast import StatsForecast
from statsforecast.models import ADIDA, CrostonSBA, Naive, SeasonalExponentialSmoothing, SeasonalNaive, TSB

MODELS = [
    Naive(),
    SeasonalNaive(season_length=7),
    SeasonalExponentialSmoothing(season_length=7, alpha=0.2),
    CrostonSBA(),
    TSB(alpha_d=0.2, alpha_p=0.2),
    ADIDA(),
]

def forecast(train: pd.DataFrame, horizon: int = 7) -> pd.DataFrame:
    sf = StatsForecast(models=MODELS, freq="D", n_jobs=2, fallback_model=Naive())
    return sf.forecast(df=train[["unique_id", "ds", "y"]], h=horizon)

def metrics(frame: pd.DataFrame, model: str) -> dict:
    actual = frame["actual"].sum()
    return {
        "model": model,
        "wape_pct": 100 * (frame["actual"] - frame[model]).abs().sum() / actual,
        "bias_pct": 100 * (frame[model] - frame["actual"]).sum() / actual,
        "mae": (frame["actual"] - frame[model]).abs().mean(),
    }
