"""Executable demonstration: Hyperbolic equations."""

import numpy as np


def main():
    print("Hyperbolic equations")
    print("u_tt=c2 nabla2 u")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

