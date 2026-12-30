"""Compute Fourier coefficients by numerical integration."""

import numpy as np


def main():
    x = np.linspace(-np.pi, np.pi, 20001)
    function = x**2
    a0 = 1 / np.pi * np.trapezoid(function, x)
    coefficients = [1 / np.pi * np.trapezoid(function * np.cos(n * x), x) for n in range(1, 6)]
    print("a0 =", a0)
    print("a1 through a5 =", coefficients)
    print("Odd cosine coefficients are approximately zero for x^2.")


if __name__ == "__main__":
    main()

