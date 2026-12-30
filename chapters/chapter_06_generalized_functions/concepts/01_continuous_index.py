"""Treat a function as a continuously indexed vector and compute its norm."""

import numpy as np


def main():
    x = np.linspace(-2, 2, 20001)
    function = np.exp(-x**2)
    norm_squared = np.trapezoid(function**2, x)
    inner_product = np.trapezoid(function * x * function, x)
    print("Approximate ||f||^2 =", norm_squared)
    print("<f, x f> for an even Gaussian =", inner_product)


if __name__ == "__main__":
    main()

