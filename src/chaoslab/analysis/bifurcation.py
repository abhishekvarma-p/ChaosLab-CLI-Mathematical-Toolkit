from chaoslab.systems.logistic import orbit


def points(r_min=2.5, r_max=4.0, samples=100, iterations=100,
           discard=500, x0=0.2):
    """Return (r, x) pairs for a logistic-map bifurcation diagram."""
    if r_min >= r_max:
        raise ValueError("r_min must be smaller than r_max")
    if samples < 2 or iterations <= 0 or discard < 0:
        raise ValueError("samples >= 2, iterations > 0, discard >= 0 required")
    result = []
    for index in range(samples):
        r = r_min + (r_max-r_min)*index/(samples-1)
        result.extend((r, x) for x in orbit(r, x0, iterations, discard))
    return result
