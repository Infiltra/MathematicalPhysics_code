"""Executable demonstration: Confluent hypergeometric function."""

import math
import numpy as np


def main():
    print("Confluent hypergeometric function")
    print("1F1(a;c;z)")
    z=0.4; a,c=1.,2.; series=sum(np.prod([a+k for k in range(n)])/np.prod([c+k for k in range(n)])*z**n/math.factorial(n) for n in range(12)); print('1F1 approximation:',series)


if __name__ == "__main__":
    main()

