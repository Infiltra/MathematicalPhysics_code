"""Visualize Gaussian approximations to the Dirac delta."""

import numpy as np
import matplotlib.pyplot as plt


def gaussian_delta(x, width):
    return np.exp(-(x / width) ** 2) / (np.sqrt(np.pi) * width)


def main():
    x = np.linspace(-2, 2, 2000)
    fig, ax = plt.subplots(figsize=(7, 4))
    for width in (0.5, 0.25, 0.1):
        curve = gaussian_delta(x, width)
        ax.plot(x, curve, label=f"width={width}")
        print(f"width={width}, integral={np.trapezoid(curve, x):.6f}")
    ax.set_ylim(0, 7)
    ax.set_title("A normalized sequence converging to delta(x)")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

