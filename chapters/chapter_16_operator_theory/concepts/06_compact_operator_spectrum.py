"""Executable demonstration: Spectrum of compact operators."""

import numpy as np


def main():
    print("Spectrum of compact operators")
    print("nonzero eigenvalues accumulate only at 0")
    values=1/np.arange(1,8); print('Eigenvalues:',values); print('Limit:',values[-1])


if __name__ == "__main__":
    main()

