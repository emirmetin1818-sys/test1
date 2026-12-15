def calc_fee(kwh: float, hour: int) -> float:
    # Implements AC-1
    rate = 0.32 if (hour >= 22 or hour < 6) else 0.40
    return round(kwh * rate, 2)
