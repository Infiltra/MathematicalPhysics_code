"""Executable demonstration: Hypergeometric function."""

import math
import numpy as np


def main():
    print("Hypergeometric function")
    print("2F1(a,b;c;z)")
    z=0.3; a,b,c=1.,1.,2.; series=sum(np.prod([a+k for k in range(n)])*np.prod([b+k for k in range(n)])/(np.prod([c+k for k in range(n)])*math.factorial(n))*z**n for n in range(12)); print('2F1 approximation:',series)


if __name__ == "__main__":
    main()

