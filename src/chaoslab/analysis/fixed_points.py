def logistic_fixed_points(r: float) -> list[tuple[float, float]]:
    """Return fixed point and local multiplier (derivative) pairs."""
    if r == 0:
        return [(0.0, 0.0)]
    return [(0.0, r), ((r-1.0)/r, 2.0-r)]
