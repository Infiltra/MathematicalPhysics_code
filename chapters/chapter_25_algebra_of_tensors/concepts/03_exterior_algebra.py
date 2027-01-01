"""The wedge product is the antisymmetric part of a tensor product."""
import numpy as np

def wedge(v, w):
    return np.outer(v, w) - np.outer(w, v)

def main():
    result = wedge(np.array([1., 2.]), np.array([3., 4.]))
    print("v wedge w:\n", result)
    print("Antisymmetry residual:", np.linalg.norm(result + result.T))

if __name__ == "__main__":
    main()
