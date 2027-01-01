"""Executable demonstration: Perturbation theory."""

import numpy as np


def main():
    print("Perturbation theory")
    print("L=L0+epsilon L1")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

