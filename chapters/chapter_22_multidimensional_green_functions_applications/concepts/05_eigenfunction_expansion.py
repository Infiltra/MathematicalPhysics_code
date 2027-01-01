"""Executable demonstration: Eigenfunction expansion technique."""

import numpy as np


def main():
    print("Eigenfunction expansion technique")
    print("u=sum c_n phi_n")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

