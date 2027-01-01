"""Verify a discrete Green identity: L G approximates the point source."""
import numpy as np

def laplacian_matrix(n):
    diagonal = 2 * np.ones(n)
    off = -np.ones(n - 1)
    return np.diag(diagonal) + np.diag(off, 1) + np.diag(off, -1)

def main():
    operator = laplacian_matrix(20)
    column = np.linalg.solve(operator, np.eye(20)[:, 9])
    print("Green identity residual:", np.linalg.norm(operator @ column - np.eye(20)[:, 9]))

if __name__ == "__main__":
    main()
