"""Executable demonstration: Symmetries of algebraic equations."""

import numpy as np


def main():
    print("Symmetries of algebraic equations")
    print("F(x)=0")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

