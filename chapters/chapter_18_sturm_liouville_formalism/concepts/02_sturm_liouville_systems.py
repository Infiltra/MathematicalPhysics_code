"""Finite-difference Sturm-Liouville eigenproblem on [0,pi]."""
import numpy as np

def dirichlet_matrix(points: int) -> tuple[np.ndarray, float]:
    h = np.pi / (points + 1)
    diagonal, off = 2 * np.ones(points) / h**2, -np.ones(points - 1) / h**2
    return np.diag(diagonal) + np.diag(off, 1) + np.diag(off, -1), h

def main() -> None:
    matrix, _ = dirichlet_matrix(80)
    values = np.linalg.eigvalsh(matrix)
    print("Lowest finite-difference eigenvalues:", values[:4])
    print("Continuum values n^2:", np.arange(1, 5, dtype=float) ** 2)

if __name__ == "__main__":
    main()
