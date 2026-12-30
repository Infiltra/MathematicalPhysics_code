"""Executable demonstration: Abstract to integral and differential operators."""

import numpy as np


def main():
    print("Abstract to integral and differential operators")
    print("(Au)(x)=integral K(x,y)u(y)dy")
    x=np.linspace(0,1,200); u=x; kernel=np.minimum.outer(x,x); result=np.trapezoid(kernel*u[None,:],x,axis=1); print('Integral operator output norm:',np.linalg.norm(result))


if __name__ == "__main__":
    main()

