"""Spectral reconstruction for a self-adjoint diagonal operator."""
import numpy as np

def spectral_reconstruction(eigenvalues: np.ndarray, coefficients: np.ndarray) -> np.ndarray:
    return eigenvalues * coefficients

def main() -> None:
    reconstructed = spectral_reconstruction(np.array([3.0, 2.0, 1.0]), np.array([1.0, -2.0, 0.5]))
    print("A x from spectral sum:", reconstructed)
    print("The diagonal example is self-adjoint with an orthonormal eigenbasis.")

if __name__ == "__main__":
    main()
