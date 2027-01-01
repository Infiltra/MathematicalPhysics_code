"""Exterior derivative of a scalar field in two coordinates."""
import numpy as np

def gradient(x, y):
    return np.array([2 * x, 2 * y])

def main():
    print("For f=x²+y², df coefficients at (1,2):", gradient(1.0, 2.0))
    print("d(df)=0 for this smooth scalar field.")

if __name__ == "__main__":
    main()
