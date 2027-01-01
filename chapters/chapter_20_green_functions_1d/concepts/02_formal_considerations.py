"""A discrete Green matrix is the inverse of the differential operator."""
import numpy as np

def main():
    operator = np.array([[2.0, -1.0], [-1.0, 2.0]])
    green_matrix = np.linalg.inv(operator)
    print("Green matrix:\n", green_matrix)
    print("Inverse residual:", np.linalg.norm(operator @ green_matrix - np.eye(2)))

if __name__ == "__main__":
    main()
