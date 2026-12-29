"""Introduce the non-commutative product through a matrix commutator."""

import numpy as np


def main():
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    b = np.array([[0.0, 0.0], [1.0, 0.0]])
    ab = a @ b
    ba = b @ a
    commutator = ab - ba

    print("A B =\n", ab)
    print("B A =\n", ba)
    print("[A, B] = A B - B A =\n", commutator)
    print("Matrices form an algebra, but matrix multiplication is generally not commutative.")


if __name__ == "__main__":
    main()

