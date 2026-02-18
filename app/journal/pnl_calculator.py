def calculate_pnl(entry_price, exit_price, size, position):
    if position == "buy":
        return (exit_price - entry_price) * size * 100  # Gold points
    return (entry_price - exit_price) * size * 100