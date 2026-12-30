"""Executable demonstration: Numerical solutions of ODEs."""

import numpy as np


def main():
    print("Numerical solutions of ODEs")
    print("y_{n+1}=y_n+h f(x_n,y_n)")
    h=0.01; y=1.; x=0.
    for _ in range(100): y += h*y; x += h
    print('Euler solution y(1):',y); print('Exact:',np.e)


if __name__ == "__main__":
    main()

