"""Executable demonstration: WKB method."""

import numpy as np


def main():
    print("WKB method")
    print("y~A(x) exp(i integral k dx)")
    x=np.linspace(0.1,4,500); k=np.sqrt(x); phase=np.trapezoid(k,x); print('Accumulated phase:',phase); print('Local wavenumber at x=4:',k[-1])


if __name__ == "__main__":
    main()

