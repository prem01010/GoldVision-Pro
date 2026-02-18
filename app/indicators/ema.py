import pandas as pd


def calculate_ema(close, period=200):
    return pd.Series(close).ewm(span=period, adjust=False).mean().values
