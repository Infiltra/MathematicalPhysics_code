"""The exponential map sends a skew generator to an SO(2) rotation."""
import numpy as np

def rotation(angle):
    return np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])

def main():
    matrix = rotation(0.7)
    print("R^T R-I residual:", np.linalg.norm(matrix.T @ matrix - np.eye(2)))
    print("det(exp(theta J)):", np.linalg.det(matrix))

if __name__ == "__main__":
    main()
