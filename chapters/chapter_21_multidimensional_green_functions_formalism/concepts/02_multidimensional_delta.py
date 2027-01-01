"""Executable demonstration: Multidimensional Green functions and delta functions."""

import numpy as np


def main():
    print("Multidimensional Green functions and delta functions")
    print("nabla^2 G=delta")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

