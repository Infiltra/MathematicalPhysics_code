"""Executable demonstration: Bounded operators in Hilbert spaces."""

import numpy as np


def main():
    print("Bounded operators in Hilbert spaces")
    print("||Au||<=C||u||")
    a=np.array([[1.,2.],[0.,1.]]); print('Operator norm estimate:',np.linalg.norm(a,2))


if __name__ == "__main__":
    main()

