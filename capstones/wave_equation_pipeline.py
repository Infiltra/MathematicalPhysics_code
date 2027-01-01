"""A compact wave-equation capstone joining Chapters 18, 19, 20, 22, and 30."""

from __future__ import annotations

import argparse

import numpy as np


def sine_coefficients(function, modes: int, grid: np.ndarray) -> np.ndarray:
    return np.array([
        2 / np.pi * np.trapezoid(function(grid) * np.sin(n * grid), grid)
        for n in range(1, modes + 1)
    ])


def wave_solution(x: np.ndarray, time: float, coefficients: np.ndarray, speed: float = 1.0) -> np.ndarray:
    return sum(
        coefficient * np.cos(speed * n * time) * np.sin(n * x)
        for n, coefficient in enumerate(coefficients, start=1)
    )


def green_static_solution(x: np.ndarray, source) -> np.ndarray:
    kernel = np.minimum(x[:, None], x[None, :]) * (1 - np.maximum(x[:, None], x[None, :]))
    return np.trapezoid(kernel * source(x)[None, :], x, axis=1)


def action(field: np.ndarray, grid: np.ndarray) -> float:
    spacing = grid[1] - grid[0]
    gradient = np.gradient(field, spacing)
    return float(np.trapezoid(0.5 * gradient**2 - 0.5 * field**2, grid))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()

    x = np.linspace(0.0, np.pi, 1001)
    initial = lambda values: np.sin(values) + 0.35 * np.sin(2 * values)
    coefficients = sine_coefficients(initial, modes=12, grid=x)
    displacement = wave_solution(x, time=0.8, coefficients=coefficients)
    source = lambda values: np.sin(values)
    static_response = green_static_solution(x / np.pi, lambda values: source(values * np.pi))
    print("First five eigenfunction coefficients:", coefficients[:5])
    print("Wave displacement range at t=0.8:", displacement.min(), displacement.max())
    print("Green response range:", static_response.min(), static_response.max())
    print("Spatial action of wave snapshot:", action(displacement, x))

    if args.plot:
        import matplotlib.pyplot as plt

        fig, axes = plt.subplots(1, 3, figsize=(13, 3.5))
        axes[0].plot(x, initial(x), label="initial")
        axes[0].plot(x, displacement, label="t=0.8")
        axes[0].set_title("Wave modes")
        axes[0].legend()
        axes[1].plot(x / np.pi, static_response)
        axes[1].set_title("Green response")
        axes[2].stem(np.arange(1, 13), coefficients)
        axes[2].set_title("Eigenfunction coefficients")
        fig.tight_layout()
        fig.savefig("wave_equation_capstone.png", dpi=160)
        print("Saved wave_equation_capstone.png")


if __name__ == "__main__":
    main()
