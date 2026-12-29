"""Visualize the determinant as signed area scaling."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    matrix = np.array([[1.5, 0.5], [0.2, 1.2]])
    square = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0]], dtype=float)
    transformed = matrix @ square
    determinant = np.linalg.det(matrix)
    print("det(A) =", determinant)
    print("The unit square area becomes", abs(determinant))

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.plot(square[0], square[1], "o-", label="unit square")
    ax.plot(transformed[0], transformed[1], "o-", label="transformed square")
    ax.set_aspect("equal")
    ax.grid(alpha=0.25)
    ax.set_title("The determinant measures oriented area scaling")
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

