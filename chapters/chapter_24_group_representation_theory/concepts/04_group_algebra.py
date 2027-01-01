"""Multiplication in the group algebra of C3 by cyclic convolution."""
import numpy as np

def cyclic_convolution(a, b):
    return np.array([sum(a[j] * b[(k - j) % len(b)] for j in range(len(a))) for k in range(len(a))])

def main():
    a, b = np.array([1, 2, 0]), np.array([0, 1, 1])
    print("Product coefficients in C[C3]:", cyclic_convolution(a, b))

if __name__ == "__main__":
    main()
