"""Executable demonstration: Gamma and Beta functions."""

import numpy as np


def main():
    print("Gamma and Beta functions")
    print("B(x,y)=Gamma(x)Gamma(y)/Gamma(x+y)")
    import math; x,y=2.5,3.0; print('Gamma(x):', math.gamma(x)); print('Beta(x,y):', math.gamma(x)*math.gamma(y)/math.gamma(x+y))


if __name__ == "__main__":
    main()

