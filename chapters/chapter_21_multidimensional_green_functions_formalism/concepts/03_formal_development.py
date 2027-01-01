"""Executable demonstration: Formal development."""

import numpy as np


def main():
    print("Formal development")
    print("L G=delta")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

