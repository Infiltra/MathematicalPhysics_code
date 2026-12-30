"""Executable demonstration: Method of steepest descent."""

import numpy as np


def main():
    print("Method of steepest descent")
    print("integral exp(-lambda phi(x))")
    x=np.linspace(-3,3,10000); value=np.trapezoid(np.exp(-5*x*x),x); print('Gaussian integral estimate:',value); print('Exact asymptotic scale:',np.sqrt(np.pi/5))


if __name__ == "__main__":
    main()

