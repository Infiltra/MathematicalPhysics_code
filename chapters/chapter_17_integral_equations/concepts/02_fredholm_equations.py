"""Nyström-style discretisation of a Fredholm equation of the second kind."""
import numpy as np

def solve_fredholm(kernel: np.ndarray, forcing: np.ndarray, coupling: float) -> np.ndarray:
    return np.linalg.solve(np.eye(len(forcing)) - coupling * kernel, forcing)

def main() -> None:
    kernel = np.array([[0.2, 0.1], [0.1, 0.3]])
    forcing = np.array([1.0, 0.0])
    solution = solve_fredholm(kernel, forcing, 1.0)
    print("Discrete solution of (I-K)u=f:", solution)
    print("Residual norm:", np.linalg.norm((np.eye(2) - kernel) @ solution - forcing))

if __name__ == "__main__":
    main()
