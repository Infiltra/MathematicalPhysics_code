"""Executable demonstration: Applications to ODEs."""

import numpy as np


def main():
    print("Applications to ODEs")
    print("y'=f(y)")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

