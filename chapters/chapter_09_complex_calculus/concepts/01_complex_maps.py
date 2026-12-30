"""Visualize the image of a grid under z -> z^2."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    values = np.linspace(-1.5, 1.5, 13)
    fig, ax = plt.subplots(figsize=(7, 7))
    for value in values:
        line = value + 1j * np.linspace(-1.5, 1.5, 400)
        image = line**2
        ax.plot(image.real, image.imag, color="tab:blue", alpha=0.45)
        line = np.linspace(-1.5, 1.5, 400) + 1j * value
        image = line**2
        ax.plot(image.real, image.imag, color="tab:orange", alpha=0.45)
    ax.set_aspect("equal")
    ax.set_title("Complex map z -> z²")
    ax.grid(alpha=0.25)
    plt.show()


if __name__ == "__main__":
    main()

