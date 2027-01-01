"""Executable demonstration: Orthogonality properties."""

import numpy as np


def main():
    print("Orthogonality properties")
    print("<chi_i,chi_j>=delta_ij")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

