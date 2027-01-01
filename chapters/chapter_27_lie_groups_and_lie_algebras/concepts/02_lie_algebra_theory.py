"""The matrix commutator satisfies antisymmetry and the Jacobi identity."""
import numpy as np

def bracket(a, b):
    return a @ b - b @ a

def main():
    x = np.array([[0., 1.], [0., 0.]])
    y = np.array([[0., 0.], [1., 0.]])
    z = np.eye(2)
    jacobi = bracket(x, bracket(y, z)) + bracket(y, bracket(z, x)) + bracket(z, bracket(x, y))
    print("[X,Y]=\n", bracket(x, y))
    print("Jacobi residual:", np.linalg.norm(jacobi))

if __name__ == "__main__":
    main()
