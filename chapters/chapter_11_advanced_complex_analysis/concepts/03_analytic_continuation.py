"""Executable demonstration: Analytic continuation."""

import numpy as np


def main():
    print("Analytic continuation")
    print("f(z)=sum z^n")
    z=0.8; partial=sum(z**n for n in range(20)); print('Geometric continuation:', 1/(1-z)); print('Partial sum:', partial)


if __name__ == "__main__":
    main()

