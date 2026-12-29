"""Reconstruct a symmetric matrix from its orthonormal eigenprojectors."""

import numpy as np


def main():
    matrix = np.array([[3.0, 1.0], [1.0, 3.0]])
    values, vectors = np.linalg.eigh(matrix)
    projectors = [np.outer(vectors[:, i], vectors[:, i]) for i in range(len(values))]
    reconstructed = sum(value * projector for value, projector in zip(values, projectors))

    print("Eigenvalues:", values)
    for i, projector in enumerate(projectors):
        print(f"P_{i} =\n", projector)
    print("Reconstructed A =\n", reconstructed)
    print("Reconstruction exact?", np.allclose(matrix, reconstructed))
    print("Sum of projectors = I?", np.allclose(sum(projectors), np.eye(2)))


if __name__ == "__main__":
    main()

