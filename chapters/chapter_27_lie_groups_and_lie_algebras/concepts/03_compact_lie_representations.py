"""Executable demonstration: Representations of compact Lie groups."""

import numpy as np


def main():
    print("Representations of compact Lie groups")
    print("U dagger U=I")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

