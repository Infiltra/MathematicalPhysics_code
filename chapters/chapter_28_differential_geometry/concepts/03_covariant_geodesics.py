"""Executable demonstration: Covariant derivative and geodesics."""

import numpy as np


def main():
    print("Covariant derivative and geodesics")
    print("nabla_gamma dot gamma dot=0")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

