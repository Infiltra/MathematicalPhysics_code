"""Visualize a linear transformation as a matrix acting on a grid."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    matrix = np.array([[1.2, 0.6], [-0.2, 1.1]])
    vector = np.array([1.0, 1.5])
    transformed = matrix @ vector

    print("T =\n", matrix)
    print("v =", vector)
    print("T(v) =", transformed)
    print("det(T) =", np.linalg.det(matrix), "(area scale factor)")

    values = np.arange(-3, 4)
    fig, ax = plt.subplots(figsize=(7, 6))
    for x in values:
        source = np.array([[x, -3], [x, 3]], dtype=float)
        target = source @ matrix.T
        ax.plot(target[:, 0], target[:, 1], color="tab:blue", alpha=0.35)
    for y in values:
        source = np.array([[-3, y], [3, y]], dtype=float)
        target = source @ matrix.T
        ax.plot(target[:, 0], target[:, 1], color="tab:orange", alpha=0.35)
    ax.quiver(0, 0, *transformed, angles="xy", scale_units="xy", scale=1, color="tab:green", label="T(v)")
    ax.axhline(0, color="0.4", linewidth=0.8)
    ax.axvline(0, color="0.4", linewidth=0.8)
    ax.set_aspect("equal")
    ax.set_title("A matrix transforms the coordinate grid")
    ax.grid(alpha=0.2)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

