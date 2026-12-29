"""Demonstrate that trace is unchanged by a similarity transformation."""

import numpy as np


def main():
    matrix = np.array([[2.0, 1.0], [0.0, 3.0]])
    change = np.array([[1.0, 1.0], [1.0, -1.0]])
    similar = np.linalg.inv(change) @ matrix @ change
    print("A =\n", matrix)
    print("S^-1 A S =\n", similar)
    print("trace(A) =", np.trace(matrix))
    print("trace(S^-1 A S) =", np.trace(similar))


if __name__ == "__main__":
    main()

