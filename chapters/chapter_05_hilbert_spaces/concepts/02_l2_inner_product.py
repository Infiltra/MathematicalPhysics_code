"""Compute the inner product and norm of square-summable sequences."""

import numpy as np


def inner_product(first, second):
    return np.vdot(first, second)


def main():
    x = 1 / np.arange(1, 1001, dtype=float)
    y = (-1.0) ** np.arange(1, 1001) / np.arange(1, 1001, dtype=float)
    print("<x,y> =", inner_product(x, y))
    print("||x|| =", np.linalg.norm(x))
    print("||y|| =", np.linalg.norm(y))
    print("Finite truncation of x is square-summable:", np.sum(abs(x) ** 2) < np.inf)


if __name__ == "__main__":
    main()

