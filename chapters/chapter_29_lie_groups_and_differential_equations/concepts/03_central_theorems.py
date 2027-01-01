"""Executable demonstration: Central theorems."""

import numpy as np


def main():
    print("Central theorems")
    print("invariant solutions")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

