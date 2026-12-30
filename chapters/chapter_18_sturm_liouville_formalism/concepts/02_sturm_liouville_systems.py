"""Executable demonstration: Sturm-Liouville systems."""

import numpy as np


def main():
    print("Sturm-Liouville systems")
    print("-(p y')'+q y=lambda w y")
    x=np.linspace(0,np.pi,1000); y=np.sin(x); print('Boundary values:',y[0],y[-1])


if __name__ == "__main__":
    main()

