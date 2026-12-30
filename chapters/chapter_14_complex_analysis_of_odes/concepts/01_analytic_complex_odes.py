"""Executable demonstration: Analytic properties of complex ODEs."""

import numpy as np


def main():
    print("Analytic properties of complex ODEs")
    print("y'=a(z)y")
    z=1+1j; print('exp(z)=',np.exp(z)); print('Analytic derivative equals function:',np.exp(z))


if __name__ == "__main__":
    main()

