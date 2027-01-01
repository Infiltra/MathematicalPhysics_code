"""Executable demonstration: Differential of a map."""

import numpy as np


def main():
    print("Differential of a map")
    print("df_p")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

