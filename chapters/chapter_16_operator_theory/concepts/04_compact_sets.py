"""Executable demonstration: Compact sets."""

import numpy as np


def main():
    print("Compact sets")
    print("every sequence has a convergent subsequence")
    x=np.linspace(0,1,1000); print('Closed bounded interval is compact; endpoints:',x[0],x[-1])


if __name__ == "__main__":
    main()

