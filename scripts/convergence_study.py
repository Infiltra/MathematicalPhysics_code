"""Small convergence studies used by the learning material.

Run from the repository root:
    python scripts/convergence_study.py
    python scripts/convergence_study.py --plot
"""

from __future__ import annotations

import argparse
import math

import numpy as np


def euler_error(step: float) -> float:
    value = (1 + step) ** round(1 / step)
    return abs(value - math.e)


def sine_series_error(modes: int, points: int = 4001) -> float:
    x = np.linspace(0, np.pi, points)
    target = x
    reconstruction = sum(
        2 * (-1) ** (n + 1) * np.sin(n * x) / n
        for n in range(1, modes + 1)
    )
    return float(np.sqrt(np.trapezoid((target - reconstruction) ** 2, x)))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plot", action="store_true", help="save a convergence plot")
    args = parser.parse_args()

    steps = np.array([0.2, 0.1, 0.05, 0.025])
    errors = np.array([euler_error(float(step)) for step in steps])
    modes = np.array([2, 4, 8, 16, 32])
    series_errors = np.array([sine_series_error(int(mode)) for mode in modes])
    print("Forward Euler convergence for y'=y at t=1")
    for step, error in zip(steps, errors):
        print(f"  h={step:.3f}  error={error:.6e}")
    print("Sine-series L2 convergence for f(x)=x")
    for mode, error in zip(modes, series_errors):
        print(f"  modes={mode:2d}  error={error:.6e}")

    if args.plot:
        import matplotlib.pyplot as plt

        fig, axes = plt.subplots(1, 2, figsize=(10, 4))
        axes[0].loglog(steps, errors, "o-")
        axes[0].set(xlabel="step h", ylabel="absolute error", title="Euler")
        axes[0].invert_xaxis()
        axes[1].loglog(modes, series_errors, "o-")
        axes[1].set(xlabel="number of modes", ylabel="L2 error", title="Sine expansion")
        fig.tight_layout()
        fig.savefig("convergence_study.png", dpi=160)
        print("Saved convergence_study.png")


if __name__ == "__main__":
    main()
