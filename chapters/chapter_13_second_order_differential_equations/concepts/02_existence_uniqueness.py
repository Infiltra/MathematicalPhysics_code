"""Executable demonstration: Existence and uniqueness."""

import numpy as np


def main():
    print("Existence and uniqueness")
    print("y'=f(x,y), y(x0)=y0")
    x=np.linspace(0,1,100); y=np.exp(x); print("Unique solution of y'=y, y(0)=1:",y[-1])


if __name__ == "__main__":
    main()

