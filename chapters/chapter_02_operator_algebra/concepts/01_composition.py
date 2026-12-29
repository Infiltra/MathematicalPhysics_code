"""Operator composition: matrix multiplication is usually non-commutative."""

import numpy as np


def main():
    rotation = np.array([[0.0, -1.0], [1.0, 0.0]])
    stretch = np.array([[2.0, 0.0], [0.0, 0.5]])
    vector = np.array([1.0, 1.0])
    first = stretch @ rotation
    second = rotation @ stretch

    print("S(R(v)) =", first @ vector)
    print("R(S(v)) =", second @ vector)
    print("S R =\n", first)
    print("R S =\n", second)
    print("Do the operators commute?", np.allclose(first, second))


if __name__ == "__main__":
    main()

