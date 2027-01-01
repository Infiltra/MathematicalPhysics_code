"""Executable demonstration: Curves and tangent vectors."""

import numpy as np


def main():
    print("Curves and tangent vectors")
    print("gamma dot")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

