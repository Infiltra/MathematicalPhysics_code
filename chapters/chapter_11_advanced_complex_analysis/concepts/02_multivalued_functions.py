"""Executable demonstration: Multivalued functions."""

import numpy as np


def main():
    print("Multivalued functions")
    print("log(z)=ln|z|+i(arg z+2 pi k)")
    z=1j; print('Principal log(i):', np.log(z)); print('Branches differ by 2 pi i')


if __name__ == "__main__":
    main()

