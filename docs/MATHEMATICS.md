# Mathematical reference

## Logistic map
`x[n+1] = r*x[n]*(1-x[n])`

The fixed points are `x*=0` and `x*=(r-1)/r` (for nonzero `r`).
The derivative is `f'(x)=r*(1-2*x)`. The finite-time Lyapunov estimate is
the average of `ln(abs(f'(x_n)))` along an orbit.

## Hénon map
`x[n+1] = 1-a*x[n]^2+y[n]`
`y[n+1] = b*x[n]`

## Lorenz system
`dx/dt = sigma*(y-x)`
`dy/dt = x*(rho-z)-y`
`dz/dt = x*y-beta*z`

Integrated using fixed-step classical RK4.

## Mandelbrot set
For each complex parameter `c`, iterate `z[n+1]=z[n]^2+c`, starting at zero.
The output records the iteration at which `|z|` exceeds 2, or the maximum
iteration count if it does not escape.
