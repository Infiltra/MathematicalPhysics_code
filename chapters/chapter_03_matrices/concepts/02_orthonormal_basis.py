"""Construct an orthonormal basis using Gram-Schmidt."""

import numpy as np


def gram_schmidt(vectors):
    result = []
    for vector in vectors:
        candidate = np.asarray(vector, dtype=float).copy()
        for basis_vector in result:
            candidate -= np.dot(candidate, basis_vector) * basis_vector
        norm = np.linalg.norm(candidate)
        if np.isclose(norm, 0):
            raise ValueError("Input vectors are linearly dependent")
        result.append(candidate / norm)
    return np.array(result)


def main():
    basis = gram_schmidt([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
    print("Orthonormal basis rows:\n", basis)
    print("Q Q^T =\n", basis @ basis.T)


if __name__ == "__main__":
    main()

