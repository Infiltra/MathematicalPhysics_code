"""Executable demonstration: Applications to known PDEs."""

import numpy as np


def main():
    print("Applications to known PDEs")
    print("u_t+u u_x=0")
    x = np.linspace(0, 1, 1000)
    signal = np.sin(2 * np.pi * x)
    print("Sample norm:", np.linalg.norm(signal))


if __name__ == "__main__":
    main()

