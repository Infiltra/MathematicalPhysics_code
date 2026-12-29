"""Basic matrix operations as coordinate representations of operators."""

import numpy as np


def main():
    a = np.array([[2.0, 1.0], [1.0, 3.0]])
    b = np.array([[1.0, -1.0], [2.0, 0.0]])
    vector = np.array([3.0, 1.0])
    print("A + B =\n", a + b)
    print("A B =\n", a @ b)
    print("A(v) =", a @ vector)
    print("solve A x = v -> x =", np.linalg.solve(a, vector))
    print("A @ A^-1 =\n", a @ np.linalg.inv(a))


if __name__ == "__main__":
    main()

