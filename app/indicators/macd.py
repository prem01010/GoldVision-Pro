import pandas as pd


def calculate_macd(close, fast=12, slow=26, signal=9):
    close = pd.Series(close)

    ema_fast = close.ewm(span=fast, adjust=False).mean()
    ema_slow = close.ewm(span=slow, adjust=False).mean()

    macd = ema_fast - ema_slow
    signal_line = macd.ewm(span=signal, adjust=False).mean()

    histogram = macd - signal_line

    return macd.values, signal_line.values, histogram.values
