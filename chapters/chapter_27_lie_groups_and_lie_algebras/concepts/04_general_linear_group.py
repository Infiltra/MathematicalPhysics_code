"""The general linear group consists of invertible matrices."""
import numpy as np

def main():
    matrix = np.array([[2., 1.], [1., 1.]])
    inverse = np.linalg.inv(matrix)
    print("det(A)=", np.linalg.det(matrix))
    print("A A^-1-I residual:", np.linalg.norm(matrix @ inverse - np.eye(2)))

if __name__ == "__main__":
    main()
