"""Executable demonstration: Power-series solutions."""

import math
import numpy as np


def main():
    print("Power-series solutions")
    print("y=sum a_n x^n")
    x=0.5; approximation=sum(x**n/math.factorial(n) for n in range(12)); print('Taylor approximation to exp(0.5):',approximation)


if __name__ == "__main__":
    main()

