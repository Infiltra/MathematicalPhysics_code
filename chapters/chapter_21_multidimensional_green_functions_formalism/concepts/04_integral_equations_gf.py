"""Green operator solution of a discrete inhomogeneous equation."""
import numpy as np

def main():
    operator = np.diag(2 * np.ones(5)) + np.diag(-np.ones(4), 1) + np.diag(-np.ones(4), -1)
    forcing = np.array([0, 1, 2, 1, 0.], dtype=float)
    solution = np.linalg.solve(operator, forcing)
    print("Solution Gf:", solution)
    print("Residual:", np.linalg.norm(operator @ solution - forcing))

if __name__ == "__main__":
    main()
