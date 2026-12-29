"""Find eigenvalues and show the defining relation A v = lambda v."""

import numpy as np


def main():
    matrix = np.array([[2.0, 1.0], [1.0, 2.0]])
    values, vectors = np.linalg.eigh(matrix)
    print("A =\n", matrix)
    for value, vector in zip(values, vectors.T):
        print(f"lambda = {value:.3f}, v = {vector}, A v = {matrix @ vector}")
        assert np.allclose(matrix @ vector, value * vector)


if __name__ == "__main__":
    main()

