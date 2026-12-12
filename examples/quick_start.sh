#!/usr/bin/env bash
set -e
chaoslab logistic --r 3.9 --iterations 15
chaoslab lyapunov --r 4.0
chaoslab fixed-points --r 3.2
chaoslab lorenz --steps 500 --output lorenz.csv
