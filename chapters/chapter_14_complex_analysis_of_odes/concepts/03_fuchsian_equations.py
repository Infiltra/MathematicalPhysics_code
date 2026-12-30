"""Executable demonstration: Fuchsian differential equations."""

import numpy as np


def main():
    print("Fuchsian differential equations")
    print("regular singular point")
    rho=np.roots([1,-1,-2]); print('Indicial roots:',rho)


if __name__ == "__main__":
    main()

