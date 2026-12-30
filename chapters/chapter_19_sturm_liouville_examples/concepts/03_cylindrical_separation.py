"""Executable demonstration: Separation in cylindrical coordinates."""

import numpy as np


def main():
    print("Separation in cylindrical coordinates")
    print("u(r,theta,z)=R(r)Theta(theta)Z(z)")
    r=np.linspace(0,1,100); print('Radial sample:',r[:3]); print('Angular modes are periodic')


if __name__ == "__main__":
    main()

