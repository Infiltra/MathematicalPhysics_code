"""Executable demonstration: Mathematical induction."""

import numpy as np


def main():
    print("Mathematical induction")
    print("P(1), P(n)=>P(n+1)")
    values = np.arange(1, 11)
    print("Sample values:", values)


if __name__ == "__main__":
    main()

