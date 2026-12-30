"""Executable demonstration: Formal considerations."""

import numpy as np


def main():
    print("Formal considerations")
    print("G=L^-1")
    a=np.diag([1.,2.,3.]); print('Inverse operator:',np.linalg.inv(a))


if __name__ == "__main__":
    main()

