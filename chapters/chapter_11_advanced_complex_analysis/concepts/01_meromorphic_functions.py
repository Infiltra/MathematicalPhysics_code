"""Executable demonstration: Meromorphic functions."""

import numpy as np


def main():
    print("Meromorphic functions")
    print("f(z)=1/(z^2+1)")
    poles=[1j,-1j]; print('Poles:', poles); print('Residue at i:', 1/(2j))


if __name__ == "__main__":
    main()

