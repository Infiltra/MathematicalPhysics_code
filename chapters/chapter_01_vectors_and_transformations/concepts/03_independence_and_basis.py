"""Test independence and recover coordinates in a chosen basis."""

import numpy as np


def coordinates(vector, basis):
    """Return coefficients c such that basis @ c = vector."""
    return np.linalg.solve(np.column_stack(basis), vector)


def main():
    e1 = np.array([1.0, 0.0])
    e2 = np.array([0.0, 1.0])
    skew_basis = [np.array([1.0, 1.0]), np.array([1.0, -1.0])]
    vector = np.array([3.0, 1.0])

    standard_coordinates = coordinates(vector, [e1, e2])
    skew_coordinates = coordinates(vector, skew_basis)

    print("Standard basis coordinates:", standard_coordinates)
    print("Skew basis coordinates:    ", skew_coordinates)
    print("Reconstructed vector:      ", sum(c * b for c, b in zip(skew_coordinates, skew_basis)))
    print("det([skew basis vectors]) =", np.linalg.det(np.column_stack(skew_basis)))
    print("Because the determinant is non-zero, the vectors are linearly independent.")


if __name__ == "__main__":
    main()

