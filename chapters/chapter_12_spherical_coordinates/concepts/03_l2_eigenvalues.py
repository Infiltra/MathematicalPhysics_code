"""Executable demonstration: Eigenvalues of L^2."""

import numpy as np


def main():
    print("Eigenvalues of L^2")
    print("L^2 Y_lm=l(l+1)Y_lm")
    for l in range(4): print(l, l*(l+1))


if __name__ == "__main__":
    main()

