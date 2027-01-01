"""Executable demonstration: Irreducible basis functions."""

import numpy as np


def main():
    print("Irreducible basis functions")
    print("V=oplus V_i")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

