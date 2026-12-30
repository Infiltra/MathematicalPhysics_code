"""Executable demonstration: Expansions in eigenfunctions."""

import numpy as np


def main():
    print("Expansions in eigenfunctions")
    print("f=sum c_n phi_n")
    x=np.linspace(0,np.pi,10001); f=x; c1=2/np.pi*np.trapezoid(f*np.sin(x),x); print('First sine coefficient:',c1)


if __name__ == "__main__":
    main()

