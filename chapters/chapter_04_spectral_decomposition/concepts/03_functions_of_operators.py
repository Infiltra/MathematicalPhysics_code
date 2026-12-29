"""Evaluate an exponential of a symmetric operator spectrally."""

import numpy as np


def spectral_function(matrix, function):
    values, vectors = np.linalg.eigh(matrix)
    return sum(function(value) * np.outer(vectors[:, i], vectors[:, i]) for i, value in enumerate(values))


def main():
    matrix = np.array([[1.0, 1.0], [1.0, 1.0]])
    exponential = spectral_function(matrix, np.exp)
    print("exp(A) from eigenvalues =\n", exponential)
    print("Symmetric?", np.allclose(exponential, exponential.T))


if __name__ == "__main__":
    main()

