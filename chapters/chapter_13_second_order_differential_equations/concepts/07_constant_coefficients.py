"""Executable demonstration: Constant-coefficient ODEs."""

import numpy as np


def main():
    print("Constant-coefficient ODEs")
    print("r^2+a r+b=0")
    roots=np.roots([1,3,2]); print('Characteristic roots:',roots)


if __name__ == "__main__":
    main()

