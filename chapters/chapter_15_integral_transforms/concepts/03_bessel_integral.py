"""Executable demonstration: Integral representation of Bessel functions."""

import numpy as np


def main():
    print("Integral representation of Bessel functions")
    print("J_n(z)=1/pi integral cos(n t-z sin t)dt")
    t=np.linspace(0,np.pi,10001); value=np.trapezoid(np.cos(1*t-2*np.sin(t)),t)/np.pi; print('J_1(2) integral approximation:',value)


if __name__ == "__main__":
    main()

