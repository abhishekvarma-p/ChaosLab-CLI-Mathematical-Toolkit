import argparse
import csv
import json
import sys

from chaoslab import __version__
from chaoslab.systems.logistic import orbit as logistic_orbit, lyapunov
from chaoslab.systems.henon import orbit as henon_orbit
from chaoslab.systems.lorenz import simulate as lorenz_simulate
from chaoslab.analysis.bifurcation import points as bifurcation_points
from chaoslab.analysis.fixed_points import logistic_fixed_points
from chaoslab.fractals.mandelbrot import escape_grid, write_pgm


def write_csv(path, headers, rows):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        writer.writerows(rows)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="chaoslab",
        description="ChaosLab — mathematical experiments from your terminal."
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    p = commands.add_parser("logistic", help="Generate a logistic-map orbit")
    p.add_argument("--r", type=float, default=3.9)
    p.add_argument("--x0", type=float, default=0.2)
    p.add_argument("--iterations", type=int, default=20)
    p.add_argument("--discard", type=int, default=0)
    p.add_argument("--output", help="Optional CSV output path")

    p = commands.add_parser("lyapunov", help="Estimate logistic-map Lyapunov exponent")
    p.add_argument("--r", type=float, default=4.0)
    p.add_argument("--x0", type=float, default=0.213)
    p.add_argument("--iterations", type=int, default=10000)
    p.add_argument("--discard", type=int, default=1000)

    p = commands.add_parser("bifurcation", help="Generate logistic bifurcation data")
    p.add_argument("--r-min", type=float, default=2.5)
    p.add_argument("--r-max", type=float, default=4.0)
    p.add_argument("--samples", type=int, default=100)
    p.add_argument("--iterations", type=int, default=100)
    p.add_argument("--discard", type=int, default=500)
    p.add_argument("--output", default="bifurcation.csv")

    p = commands.add_parser("lorenz", help="Simulate the Lorenz system")
    p.add_argument("--sigma", type=float, default=10.0)
    p.add_argument("--rho", type=float, default=28.0)
    p.add_argument("--beta", type=float, default=8.0/3.0)
    p.add_argument("--dt", type=float, default=0.01)
    p.add_argument("--steps", type=int, default=1000)
    p.add_argument("--output", default="lorenz.csv")

    p = commands.add_parser("henon", help="Generate a Hénon-map orbit")
    p.add_argument("--a", type=float, default=1.4)
    p.add_argument("--b", type=float, default=0.3)
    p.add_argument("--x0", type=float, default=0.0)
    p.add_argument("--y0", type=float, default=0.0)
    p.add_argument("--iterations", type=int, default=1000)
    p.add_argument("--discard", type=int, default=100)
    p.add_argument("--output", default="henon.csv")

    p = commands.add_parser("fixed-points", help="Analyze logistic-map fixed points")
    p.add_argument("--r", type=float, required=True)

    p = commands.add_parser("mandelbrot", help="Generate a Mandelbrot PGM image")
    p.add_argument("--width", type=int, default=80)
    p.add_argument("--height", type=int, default=40)
    p.add_argument("--iterations", type=int, default=50)
    p.add_argument("--output", default="mandelbrot.pgm")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        if args.command == "logistic":
            values = logistic_orbit(args.r, args.x0, args.iterations, args.discard)
            if args.output:
                write_csv(args.output, ["iteration", "x"],
                          enumerate(values, start=args.discard))
                print(f"Saved {len(values)} rows to {args.output}")
            else:
                for i, value in enumerate(values, start=args.discard):
                    print(f"{i:>6}  {value:.12f}")

        elif args.command == "lyapunov":
            value = lyapunov(args.r, args.x0, args.iterations, args.discard)
            classification = ("positive: chaotic separation is indicated"
                              if value > 1e-6 else
                              "negative: trajectories contract on average"
                              if value < -1e-6 else "near zero: neutral or borderline")
            print(f"Estimated Lyapunov exponent: {value:.8f}")
            print(f"Interpretation: {classification}")

        elif args.command == "bifurcation":
            data = bifurcation_points(args.r_min, args.r_max, args.samples,
                                      args.iterations, args.discard)
            write_csv(args.output, ["r", "x"], data)
            print(f"Saved {len(data)} points to {args.output}")

        elif args.command == "lorenz":
            data = lorenz_simulate(sigma=args.sigma, rho=args.rho, beta=args.beta,
                                   dt=args.dt, steps=args.steps)
            write_csv(args.output, ["time", "x", "y", "z"], data)
            print(f"Saved {len(data)} states to {args.output}")
            print("Final state:", ", ".join(f"{v:.6f}" for v in data[-1][1:]))

        elif args.command == "henon":
            data = henon_orbit(args.a, args.b, args.x0, args.y0,
                               args.iterations, args.discard)
            write_csv(args.output, ["x", "y"], data)
            print(f"Saved {len(data)} points to {args.output}")

        elif args.command == "fixed-points":
            for index, (point, multiplier) in enumerate(logistic_fixed_points(args.r), 1):
                stability = "stable" if abs(multiplier) < 1 else (
                    "unstable" if abs(multiplier) > 1 else "marginal")
                print(f"Fixed point {index}: x*={point:.8f}, "
                      f"multiplier={multiplier:.8f}, {stability}")

        elif args.command == "mandelbrot":
            grid = escape_grid(args.width, args.height, args.iterations)
            write_pgm(args.output, grid)
            print(f"Saved {args.width}x{args.height} Mandelbrot image to {args.output}")

    except (ValueError, FloatingPointError, OSError) as exc:
        print(f"chaoslab: error: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
