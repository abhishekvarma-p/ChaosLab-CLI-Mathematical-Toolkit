import math


def derivative(state, sigma=10.0, rho=28.0, beta=8.0/3.0):
    x, y, z = state
    return (sigma*(y-x), x*(rho-z)-y, x*y-beta*z)


def simulate(initial=(1.0, 1.0, 1.0), sigma=10.0, rho=28.0,
             beta=8.0/3.0, dt=0.01, steps=1000):
    """Integrate Lorenz equations with classical fourth-order Runge-Kutta."""
    if dt <= 0 or steps < 0:
        raise ValueError("dt must be positive and steps non-negative")
    state = tuple(float(v) for v in initial)
    if len(state) != 3 or not all(math.isfinite(v) for v in state):
        raise ValueError("initial state must contain three finite numbers")
    result = [(0.0, *state)]

    def add(a, b, scale):
        return tuple(x + scale*y for x, y in zip(a, b))

    for i in range(steps):
        k1 = derivative(state, sigma, rho, beta)
        k2 = derivative(add(state, k1, dt/2), sigma, rho, beta)
        k3 = derivative(add(state, k2, dt/2), sigma, rho, beta)
        k4 = derivative(add(state, k3, dt), sigma, rho, beta)
        state = tuple(
            x + dt/6*(p + 2*q + 2*r + s)
            for x, p, q, r, s in zip(state, k1, k2, k3, k4)
        )
        if not all(math.isfinite(v) for v in state):
            raise FloatingPointError("Lorenz integration became non-finite")
        result.append(((i+1)*dt, *state))
    return result
