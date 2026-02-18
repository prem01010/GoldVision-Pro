import numpy as np


def predict_next_price(close_prices):
    prices = np.array(close_prices[-50:])
    x = np.arange(len(prices))
    coef = np.polyfit(x, prices, 1)
    next_value = coef[0] * (len(prices)) + coef[1]
    return round(float(next_value), 2)
