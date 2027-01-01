"""Executable demonstration: Riemannian manifolds."""

import numpy as np


def main():
    print("Riemannian manifolds")
    print("ds2=g_ij dx_i dx_j")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

