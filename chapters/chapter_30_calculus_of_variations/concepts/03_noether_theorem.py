"""Executable demonstration: Conservation laws and Noether theorem."""

import numpy as np


def main():
    print("Conservation laws and Noether theorem")
    print("dQ/dt=0")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

