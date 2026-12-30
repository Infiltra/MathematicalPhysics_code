"""Executable demonstration: Unbounded operators with compact resolvent."""

import numpy as np


def main():
    print("Unbounded operators with compact resolvent")
    print("(L-lambda I)^-1 compact")
    a=np.diag([1.,4.,9.]); print('Resolvent singular values:',1/np.diag(a))


if __name__ == "__main__":
    main()

