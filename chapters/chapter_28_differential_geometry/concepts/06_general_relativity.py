"""Executable demonstration: General theory of relativity."""

import numpy as np


def main():
    print("General theory of relativity")
    print("G_mu nu=8 pi T_mu nu")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

