"""Compute A = Q H, the polar decomposition of a real matrix."""

import numpy as np


def polar_decomposition(matrix):
    u, singular_values, vt = np.linalg.svd(matrix)
    q = u @ vt
    h = vt.T @ np.diag(singular_values) @ vt
    return q, h


def main():
    matrix = np.array([[1.0, -2.0], [2.0, 1.0]])
    q, h = polar_decomposition(matrix)
    print("Q =\n", q)
    print("H =\n", h)
    print("Q orthogonal?", np.allclose(q.T @ q, np.eye(2)))
    print("H symmetric?", np.allclose(h, h.T))
    print("A = QH?", np.allclose(matrix, q @ h))


if __name__ == "__main__":
    main()

