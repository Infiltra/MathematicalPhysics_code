"""Executable demonstration: Definitions and examples."""

import numpy as np


def main():
    print("Definitions and examples")
    print("rho(g h)=rho(g)rho(h)")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

