"""Tensor products multiply representation dimensions and characters."""
import numpy as np

def main():
    rho = np.diag([1.0, -1.0])
    sigma = np.array([[0.0, -1.0], [1.0, 0.0]])
    product = np.kron(rho, sigma)
    print("Tensor-product dimension:", product.shape)
    print("Character product:", np.trace(rho) * np.trace(sigma), np.trace(product))

if __name__ == "__main__":
    main()
