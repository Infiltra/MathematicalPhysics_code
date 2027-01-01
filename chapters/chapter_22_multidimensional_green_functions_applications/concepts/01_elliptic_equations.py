"""Finite-difference solution of a one-dimensional elliptic boundary problem."""
import numpy as np

def main():
    n = 40
    matrix = np.diag(2 * np.ones(n)) + np.diag(-np.ones(n - 1), 1) + np.diag(-np.ones(n - 1), -1)
    forcing = np.ones(n)
    solution = np.linalg.solve(matrix, forcing)
    print("Maximum elliptic solution value:", solution.max())
    print("Residual:", np.linalg.norm(matrix @ solution - forcing))

if __name__ == "__main__":
    main()
