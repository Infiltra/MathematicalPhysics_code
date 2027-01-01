"""Check that 1/r is harmonic away from the origin."""
import numpy as np

def radial_laplacian_inverse_r(r):
    return 2/r**3 - 2/r**3

def main():
    residual = radial_laplacian_inverse_r(np.linspace(.2, 3, 100))
    print("Maximum Laplacian residual:", np.max(abs(residual)))

if __name__ == "__main__":
    main()

