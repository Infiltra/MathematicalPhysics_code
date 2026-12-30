"""Approximate the derivative of a step function with a narrow Gaussian."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    x = np.linspace(-2, 2, 2000)
    width = 0.08
    step = 0.5 * (1 + np.tanh(x / width))
    derivative = 0.5 / width / np.cosh(x / width) ** 2
    print("Integral of derivative:", np.trapezoid(derivative, x))

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(x, step, label="smoothed step")
    ax.plot(x, derivative, label="derivative -> delta")
    ax.set_title("Distributional derivative of a step")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

