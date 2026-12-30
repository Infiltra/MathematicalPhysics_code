"""Executable demonstration: General properties of ODEs."""

import numpy as np


def main():
    print("General properties of ODEs")
    print("y''+p(x)y'+q(x)y=f(x)")
    x=np.linspace(0,2,100); print('Grid points:',len(x)); print('Second-order state dimension: 2')


if __name__ == "__main__":
    main()

