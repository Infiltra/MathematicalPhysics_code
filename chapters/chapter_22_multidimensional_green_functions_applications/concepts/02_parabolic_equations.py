"""Executable demonstration: Parabolic equations."""

import numpy as np


def main():
    print("Parabolic equations")
    print("u_t=k nabla2 u")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

