"""Executable demonstration: Integral equations and Green functions."""

import numpy as np


def main():
    print("Integral equations and Green functions")
    print("u=G*f")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

