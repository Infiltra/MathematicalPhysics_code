"""Executable demonstration: Angular part of the Laplacian."""

import numpy as np


def main():
    print("Angular part of the Laplacian")
    print("L^2=-hbar^2 Delta_Omega")
    theta=np.linspace(0,np.pi,1000); y=np.cos(theta); print('Angular mode range:', y.min(), y.max())


if __name__ == "__main__":
    main()

