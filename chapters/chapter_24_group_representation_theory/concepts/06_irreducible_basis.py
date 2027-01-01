"""Fourier basis diagonalises the regular representation of C3."""
import numpy as np

def main():
    shift = np.roll(np.eye(3), 1, axis=1)
    eigenvalues = np.linalg.eigvals(shift)
    print("Regular-representation eigenvalues:", np.round(eigenvalues, 8))

if __name__ == "__main__":
    main()
