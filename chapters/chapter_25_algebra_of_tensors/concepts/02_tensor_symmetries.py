"""Symmetric and antisymmetric projections of a rank-two tensor."""
import numpy as np

def main():
    tensor = np.array([[1., 2.], [3., 4.]])
    symmetric = (tensor + tensor.T) / 2
    antisymmetric = (tensor - tensor.T) / 2
    print("Symmetric part:\n", symmetric)
    print("Antisymmetric part:\n", antisymmetric)
    print("Reconstruction error:", np.linalg.norm(symmetric + antisymmetric - tensor))

if __name__ == "__main__":
    main()
