"""Executable demonstration: Fredholm integral equations."""

import numpy as np


def main():
    print("Fredholm integral equations")
    print("(I-lambda K)u=f")
    k=np.array([[0.2,0.1],[0.1,0.3]]); f=np.array([1.,0.]); u=np.linalg.solve(np.eye(2)-k,f); print('Discrete solution:',u)


if __name__ == "__main__":
    main()

