"""Executable demonstration: Separation in spherical coordinates."""

import numpy as np


def main():
    print("Separation in spherical coordinates")
    print("u=R(r)Y_lm(theta,phi)")
    r=np.linspace(0.1,1,100); print('Radial sample:',r[:3]); print('Angular l=1 mode proportional to cos(theta)')


if __name__ == "__main__":
    main()

