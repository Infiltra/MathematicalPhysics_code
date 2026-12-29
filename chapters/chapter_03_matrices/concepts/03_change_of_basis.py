"""Convert vector coordinates between two bases."""

import numpy as np


def main():
    standard = np.eye(2)
    new_basis = np.column_stack(([1.0, 1.0], [1.0, -1.0]))
    coordinates_in_new_basis = np.array([2.0, 1.0])
    vector = new_basis @ coordinates_in_new_basis
    recovered = np.linalg.solve(standard, vector)
    back_to_new = np.linalg.solve(new_basis, vector)

    print("New basis matrix S =\n", new_basis)
    print("Vector in standard coordinates =", vector)
    print("Recovered standard coordinates =", recovered)
    print("Recovered new-basis coordinates =", back_to_new)
    print("Coordinate transformation matrix from new to standard = S")


if __name__ == "__main__":
    main()

