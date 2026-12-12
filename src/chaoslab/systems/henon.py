import math


def orbit(a: float = 1.4, b: float = 0.3, x0: float = 0.0,
          y0: float = 0.0, iterations: int = 1000,
          discard: int = 100) -> list[tuple[float, float]]:
    """Generate Hénon-map points: x'=1-a*x²+y, y'=b*x."""
    if iterations < 0 or discard < 0:
        raise ValueError("iterations and discard must be non-negative")
    x, y = x0, y0
    points = []
    for i in range(iterations + discard):
        x, y = 1.0 - a*x*x + y, b*x
        if not math.isfinite(x) or not math.isfinite(y):
            raise FloatingPointError("Hénon orbit diverged")
        if i >= discard:
            points.append((x, y))
    return points
