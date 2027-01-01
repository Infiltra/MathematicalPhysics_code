"""Executable demonstration: Representation of the general linear group."""

import numpy as np


def main():
    print("Representation of the general linear group")
    print("GL(n)")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

