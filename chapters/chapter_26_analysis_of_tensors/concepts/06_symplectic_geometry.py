"""Executable demonstration: Symplectic geometry."""

import numpy as np


def main():
    print("Symplectic geometry")
    print("d omega=0")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

