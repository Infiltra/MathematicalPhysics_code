"""Executable demonstration: Vector fields and curvature."""

import numpy as np


def main():
    print("Vector fields and curvature")
    print("nabla_X Y")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

