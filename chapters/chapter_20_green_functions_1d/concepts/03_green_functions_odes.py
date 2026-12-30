"""Executable demonstration: Green functions for ODEs."""

import numpy as np


def main():
    print("Green functions for ODEs")
    print("y(x)=integral G(x,xi)f(xi)dxi")
    x=np.linspace(0,1,1001); xi=0.4; g=np.minimum.outer(x,xi)*(1-np.maximum.outer(x,xi)); print('Kernel shape:',g.shape)


if __name__ == "__main__":
    main()

