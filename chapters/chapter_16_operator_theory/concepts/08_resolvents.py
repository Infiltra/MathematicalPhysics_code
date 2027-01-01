"""Resolvent identity for a diagonal matrix."""
import numpy as np

def resolvent(eigenvalues: np.ndarray, lam: float) -> np.ndarray:
    return np.diag(1 / (lam - eigenvalues))

def main() -> None:
    eigenvalues = np.array([1.0, 2.0, 3.0])
    left = resolvent(eigenvalues, 5.0) - resolvent(eigenvalues, 4.0)
    right = (4.0 - 5.0) * resolvent(eigenvalues, 5.0) @ resolvent(eigenvalues, 4.0)
    print("Resolvent identity residual:", np.linalg.norm(left - right))

if __name__ == "__main__":
    main()
