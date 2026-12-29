"""Evaluate powers and a polynomial of a rotation operator."""

import numpy as np


def rotation(angle):
    return np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])


def main():
    theta = np.pi / 6
    operator = rotation(theta)
    vector = np.array([1.0, 0.0])
    powered = np.linalg.matrix_power(operator, 6)
    polynomial = 1.0 * np.eye(2) - 0.5 * operator + 0.25 * (operator @ operator)

    print("R(theta)^6 v =", powered @ vector)
    print("Expected after one full turn =", vector)
    print("p(R) = I - 0.5R + 0.25R^2\n", polynomial)


if __name__ == "__main__":
    main()

