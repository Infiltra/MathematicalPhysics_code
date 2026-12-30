"""Executable demonstration: Integral representation of 1F1."""

import numpy as np


def main():
    print("Integral representation of 1F1")
    print("1F1(a;c;z)=integral representation")
    x=np.linspace(0,1,10001); value=np.trapezoid(np.exp(0.4*x),x); print('Sample exponential integral:',value)


if __name__ == "__main__":
    main()

