"""Executable demonstration: Lie groups and their algebras."""

import numpy as np


def main():
    print("Lie groups and their algebras")
    print("G exp g")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

