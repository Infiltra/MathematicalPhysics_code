"""Executable demonstration: Spectra of linear operators."""

import numpy as np


def main():
    print("Spectra of linear operators")
    print("sigma(A)={lambda: A-lambda I not invertible}")
    a=np.array([[2.,1.],[0.,3.]]); print('Spectrum:',np.linalg.eigvals(a))


if __name__ == "__main__":
    main()

