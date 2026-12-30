"""Executable demonstration: Resolvents."""

import numpy as np


def main():
    print("Resolvents")
    print("R(lambda,A)=(lambda I-A)^-1")
    a=np.diag([1.,2.]); lam=4.; print('Resolvent:',np.linalg.inv(lam*np.eye(2)-a))


if __name__ == "__main__":
    main()

