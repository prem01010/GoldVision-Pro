def calculate_confidence(predicted, current):
    diff = abs(predicted - current)
    if diff > 5:
        return 0.85
    if diff > 2:
        return 0.7
    return 0.5
