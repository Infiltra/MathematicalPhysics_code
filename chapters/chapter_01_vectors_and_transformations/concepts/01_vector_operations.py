"""Visualize vector addition and scalar multiplication in R^2."""

import numpy as np
import matplotlib.pyplot as plt


def draw_vector(ax, vector, color, label, start=(0, 0)):
    ax.quiver(*start, *vector, angles="xy", scale_units="xy", scale=1,
              color=color, width=0.008, label=label)


def main():
    a = np.array([2.0, 1.0])
    b = np.array([1.0, 2.5])
    result = a + b
    scaled = 1.5 * a

    print(f"a              = {a}")
    print(f"b              = {b}")
    print(f"a + b          = {result}")
    print(f"1.5 * a        = {scaled}")

    fig, ax = plt.subplots(figsize=(7, 6))
    draw_vector(ax, a, "tab:blue", "a")
    draw_vector(ax, b, "tab:orange", "b")
    draw_vector(ax, b, "tab:orange", "b translated", start=a)
    draw_vector(ax, result, "tab:green", "a + b")
    ax.scatter([0, a[0], result[0]], [0, a[1], result[1]], color="black", zorder=3)
    ax.axhline(0, color="0.4", linewidth=0.8)
    ax.axvline(0, color="0.4", linewidth=0.8)
    ax.set_aspect("equal")
    ax.set_xlim(-1, 4.5)
    ax.set_ylim(-1, 4.5)
    ax.set_title("Vector addition: the parallelogram rule")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

