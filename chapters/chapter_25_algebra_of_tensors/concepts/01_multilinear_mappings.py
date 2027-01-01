"""A bilinear map represented by a rank-three tensor."""
import numpy as np

def bilinear(tensor, vector, covector):
    return np.einsum('ijk,j,k->i', tensor, vector, covector)

def main():
    tensor = np.arange(8.0).reshape(2, 2, 2)
    print("T(v,w)=", bilinear(tensor, np.array([1., 2.]), np.array([3., 4.])))

if __name__ == "__main__":
    main()
