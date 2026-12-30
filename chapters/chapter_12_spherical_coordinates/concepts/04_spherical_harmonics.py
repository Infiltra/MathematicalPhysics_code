"""Executable demonstration: Spherical harmonics."""

import numpy as np


def main():
    print("Spherical harmonics")
    print("Y_lm(theta,phi)")
    theta=np.linspace(0,np.pi,1000); print('Y_10 is proportional to cos(theta); sample:', np.cos(theta[::250]))


if __name__ == "__main__":
    main()

