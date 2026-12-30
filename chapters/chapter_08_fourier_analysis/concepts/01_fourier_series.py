"""Build a square wave from its Fourier sine series."""

import numpy as np
import matplotlib.pyplot as plt


def square_wave_series(x, terms):
    return sum(4 / (np.pi * (2 * k + 1)) * np.sin((2 * k + 1) * x) for k in range(terms))


def main():
    x = np.linspace(-np.pi, np.pi, 1200)
    target = np.sign(np.sin(x))
    fig, ax = plt.subplots(figsize=(7, 4))
    for terms in (1, 3, 15):
        ax.plot(x, square_wave_series(x, terms), label=f"{terms} terms")
    ax.plot(x, target, "k--", alpha=0.5, label="square wave")
    ax.set_title("Fourier series approximation")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

