"""Executable demonstration: Calculation of Green's functions."""

import numpy as np


def main():
    print("Calculation of Green's functions")
    print("L G(x,xi)=delta(x-xi)")
    x=np.linspace(0,1,10001); xi=0.4; g=np.minimum(x,xi)*(1-np.maximum(x,xi)); print('G(0.4,0.4)=',g[np.argmin(abs(x-xi))])


if __name__ == "__main__":
    main()

