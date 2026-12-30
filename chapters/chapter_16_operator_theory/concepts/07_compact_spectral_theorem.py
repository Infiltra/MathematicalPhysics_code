"""Executable demonstration: Spectral theorem for compact operators."""

import numpy as np


def main():
    print("Spectral theorem for compact operators")
    print("A=sum lambda_n |n><n|")
    a=np.diag([3.,2.,1.]); print('Reconstructed diagonal:',np.diag(a))


if __name__ == "__main__":
    main()

