"""The permutation representation of S3 on R3 splits into trivial and standard parts."""
import numpy as np

def permutation_matrix(permutation):
    matrix = np.zeros((3, 3))
    for i, j in enumerate(permutation):
        matrix[j, i] = 1
    return matrix

def main():
    matrix = permutation_matrix((1, 2, 0))
    invariant = np.array([1.0, 1.0, 1.0])
    print("Permutation matrix:\n", matrix)
    print("Invariant-vector residual:", np.linalg.norm(matrix @ invariant - invariant))

if __name__ == "__main__":
    main()
