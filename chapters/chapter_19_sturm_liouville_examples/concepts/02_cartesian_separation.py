"""Executable demonstration: Separation in Cartesian coordinates."""

import numpy as np


def main():
    print("Separation in Cartesian coordinates")
    print("u(x,y)=X(x)Y(y)")
    x,y=np.linspace(0,1,100),np.linspace(0,1,100); X=np.sin(np.pi*x); Y=np.sinh(np.pi*y); print('Separated field shape:',np.outer(X,Y).shape)


if __name__ == "__main__":
    main()

