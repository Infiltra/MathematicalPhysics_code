"""Executable demonstration: Asymptotic Bessel behavior."""

import numpy as np


def main():
    print("Asymptotic Bessel behavior")
    print("J_n(z)~sqrt(2/(pi z)) cos(z-n pi/2-pi/4)")
    z=50.; estimate=np.sqrt(2/(np.pi*z))*np.cos(z-np.pi/2-np.pi/4); print('Large-z estimate J_1(50):',estimate)


if __name__ == "__main__":
    main()

