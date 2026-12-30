"""Executable demonstration: Second-order linear ODEs."""

import numpy as np


def main():
    print("Second-order linear ODEs")
    print("y''+omega^2 y=0")
    t=np.linspace(0,2*np.pi,1000); y=np.cos(t); print('Energy range:',(0.5*(np.sin(t)**2+y**2)).min(),(0.5*(np.sin(t)**2+y**2)).max())


if __name__ == "__main__":
    main()

