"""Compare exp(z) with its Taylor polynomial on the complex plane."""

import math
import numpy as np


def main():
    z = 1 + 0.8j
    approximation = sum(z**k / math.factorial(k) for k in range(10))
    exact = np.exp(z)
    print("exp(z)             =", exact)
    print("10-term polynomial =", approximation)
    print("absolute error      =", abs(exact - approximation))


if __name__ == "__main__":
    main()

