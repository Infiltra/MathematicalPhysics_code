"""Executable demonstration: Adjoint differential operators."""

import numpy as np


def main():
    print("Adjoint differential operators")
    print("<u,Lv>-<L* u,v>=boundary terms")
    x=np.linspace(0,1,10001); u=x*(1-x); v=x*x*(1-x); print('Boundary test functions vanish:',u[0],u[-1],v[0],v[-1])


if __name__ == "__main__":
    main()

