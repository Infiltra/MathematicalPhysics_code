"""Executable demonstration: Compact operators."""

import numpy as np


def main():
    print("Compact operators")
    print("finite-rank approximations converge")
    singular=np.array([1.,.5,.25,.125]); print('Tail after rank 2:',np.linalg.norm(singular[2:]))


if __name__ == "__main__":
    main()

