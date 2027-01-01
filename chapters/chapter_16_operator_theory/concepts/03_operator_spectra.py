"""Spectrum and resolvent of a finite-dimensional operator."""
import numpy as np

def resolvent(matrix: np.ndarray, lam: complex) -> np.ndarray:
    return np.linalg.inv(lam * np.eye(matrix.shape[0]) - matrix)

def main() -> None:
    matrix = np.array([[2.0, 1.0], [0.0, 3.0]])
    print("Spectrum:", np.linalg.eigvals(matrix))
    print("Resolvent norm at lambda=4:", np.linalg.norm(resolvent(matrix, 4.0)))

if __name__ == "__main__":
    main()
