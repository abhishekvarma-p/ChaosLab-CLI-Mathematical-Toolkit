import math


def step(x: float, r: float) -> float:
    """Return one logistic-map iteration: x_next = r*x*(1-x)."""
    if not math.isfinite(x) or not math.isfinite(r):
        raise ValueError("x and r must be finite numbers")
    return r * x * (1.0 - x)


def orbit(r: float, x0: float = 0.2, iterations: int = 100,
          discard: int = 0) -> list[float]:
    """Generate an orbit, optionally dropping initial transient values."""
    if iterations < 0 or discard < 0:
        raise ValueError("iterations and discard must be non-negative")
    x = x0
    values = []
    for _ in range(iterations + discard):
        x = step(x, r)
        values.append(x)
    return values[discard:]


def lyapunov(r: float, x0: float = 0.213, iterations: int = 10000,
             discard: int = 1000) -> float:
    """Estimate the logistic map's finite-time Lyapunov exponent."""
    if iterations <= 0 or discard < 0:
        raise ValueError("iterations must be positive and discard non-negative")
    values = orbit(r, x0, iterations, discard)
    tiny = 1e-300
    return sum(math.log(max(abs(r * (1.0 - 2.0*x)), tiny))
               for x in values) / len(values)
