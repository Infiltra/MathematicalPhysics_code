"""Rotations preserve the Euclidean metric: a Killing symmetry."""
import numpy as np

def rotation(angle):
    return np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])

def main():
    rotation_matrix = rotation(0.8)
    print("Metric preservation residual:", np.linalg.norm(rotation_matrix.T @ rotation_matrix - np.eye(2)))
    print("The rotation generator is a Killing vector field.")

if __name__ == "__main__":
    main()
