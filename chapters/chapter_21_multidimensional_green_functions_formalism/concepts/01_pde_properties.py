"""Executable demonstration: Properties of partial differential equations."""

import numpy as np


def main():
    print("Properties of partial differential equations")
    print("nabla^2 u=0")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

