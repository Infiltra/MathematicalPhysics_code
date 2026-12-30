"""Approximate a function with orthogonal sine basis functions."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    x = np.linspace(0, np.pi, 600)
    target = x * (np.pi - x)
    basis = np.array([np.sin(k * x) for k in range(1, 8)])
    coefficients = np.array([2 / np.pi * np.trapezoid(target * row, x) for row in basis])
    approximation = coefficients @ basis
    print("First seven sine coefficients:", coefficients)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(x, target, label="target")
    ax.plot(x, approximation, "--", label="7-term approximation")
    ax.set_title("Projection onto a finite-dimensional subspace")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

