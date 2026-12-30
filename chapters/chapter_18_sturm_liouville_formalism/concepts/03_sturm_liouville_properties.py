"""Executable demonstration: Properties of Sturm-Liouville systems."""

import numpy as np


def main():
    print("Properties of Sturm-Liouville systems")
    print("eigenfunctions are orthogonal")
    x=np.linspace(0,np.pi,10001); print('Integral sin(x)sin(2x):',np.trapezoid(np.sin(x)*np.sin(2*x),x))


if __name__ == "__main__":
    main()

