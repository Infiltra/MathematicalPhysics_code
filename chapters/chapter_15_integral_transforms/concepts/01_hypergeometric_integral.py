"""Executable demonstration: Integral representation of 2F1."""

import numpy as np


def main():
    print("Integral representation of 2F1")
    print("2F1(a,b;c;z)=integral representation")
    x=np.linspace(0,1,10001); value=np.trapezoid((1-x)**0.5,x); print('Sample beta-type integral:',value)


if __name__ == "__main__":
    main()

