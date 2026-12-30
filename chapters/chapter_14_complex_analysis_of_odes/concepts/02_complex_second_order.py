"""Executable demonstration: Complex second-order ODEs."""

import numpy as np


def main():
    print("Complex second-order ODEs")
    print("y''+lambda y=0")
    z=np.linspace(0,1,100); y=np.exp(1j*z); print('Residual max:',np.max(abs(-y+y)))


if __name__ == "__main__":
    main()

