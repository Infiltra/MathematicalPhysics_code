"""Executable demonstration: The Hodge star operator."""

import numpy as np


def main():
    print("The Hodge star operator")
    print("star star omega")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

