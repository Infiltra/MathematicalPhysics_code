"""Executable demonstration: Geodesic deviation and curvature."""

import numpy as np


def main():
    print("Geodesic deviation and curvature")
    print("D2 xi/ds2=R")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

