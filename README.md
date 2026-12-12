# ChaosLab CLI

A terminal-only mathematical toolkit for experimenting with nonlinear dynamics,
chaos theory, numerical simulation, and fractals. No web app, GUI, or third-party
Python dependencies are required.

## Requirements
- Python 3.10+
- Standard library only

## Install

```bash
git clone https://github.com/abhishekvarma-p/chaoslab-cli.git
cd chaoslab-cli
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -e .
```

## Commands

```bash
chaoslab --help
chaoslab logistic --r 3.9 --x0 0.2 --iterations 20
chaoslab lyapunov --r 4.0
chaoslab bifurcation --r-min 2.5 --r-max 4 --samples 30 --iterations 100 --output bifurcation.csv
chaoslab lorenz --steps 1000 --output lorenz.csv
chaoslab henon --iterations 1000 --output henon.csv
chaoslab mandelbrot --width 40 --height 20 --iterations 50 --output mandelbrot.pgm
chaoslab fixed-points --r 3.2
```

Run directly without installing:

```bash
python -m chaoslab --help
```

## Examples

### Logistic map
`x[n+1] = r*x[n]*(1-x[n])`

```bash
chaoslab logistic --r 3.9 --iterations 100
```

### Lyapunov exponent
The CLI estimates the finite-time exponent using the average logarithm of the
absolute derivative along the logistic-map orbit.

```bash
chaoslab lyapunov --r 4.0 --iterations 10000 --discard 1000
```

A positive estimate indicates local exponential separation for typical
trajectories; it is not a guarantee about every initial condition.

### Export data
Commands that support `--output` write CSV files. The Mandelbrot command writes
a portable graymap (`.pgm`) image that can be opened by many image viewers.

## Project structure

```text
chaoslab-cli/
├── src/chaoslab/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── systems/
│   │   ├── logistic.py
│   │   ├── henon.py
│   │   └── lorenz.py
│   ├── analysis/
│   │   ├── bifurcation.py
│   │   └── fixed_points.py
│   └── fractals/
│       └── mandelbrot.py
├── tests/
├── examples/
├── docs/
├── pyproject.toml
├── LICENSE
└── README.md
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Notes
This is an educational and exploratory numerical tool. Numerical results depend
on initial conditions, iteration counts, transient removal, and integration step
size. Validate convergence before using results in research.

## License
MIT.
