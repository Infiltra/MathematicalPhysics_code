"""Executable demonstration: Eigenfunction expansion of Green functions."""

import numpy as np


def main():
    print("Eigenfunction expansion of Green functions")
    print("G=sum phi_n(x)phi_n(xi)/lambda_n")
    x=np.linspace(0,np.pi,1000); xi=1.; g=sum(2/np.pi*np.sin(n*x)*np.sin(n*xi)/(n*n) for n in range(1,8)); print('Approximate Green function range:',g.min(),g.max())


if __name__ == "__main__":
    main()

