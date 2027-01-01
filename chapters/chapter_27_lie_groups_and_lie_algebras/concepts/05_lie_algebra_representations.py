"""A representation preserves the matrix Lie bracket."""
import numpy as np

def bracket(a, b):
    return a @ b - b @ a

def main():
    x = np.array([[0., 1.], [0., 0.]])
    y = np.array([[0., 0.], [1., 0.]])
    rho = lambda matrix: matrix
    residual = rho(bracket(x, y)) - bracket(rho(x), rho(y))
    print("Representation bracket residual:", np.linalg.norm(residual))

if __name__ == "__main__":
    main()
