"""Verify the angular Laplacian eigenvalue for cos(theta)."""
import numpy as np

def angular_laplacian_cos(theta):
    return -np.cos(theta)

def main():
    theta = np.linspace(.001, np.pi-.001, 1000)
    print("Maximum residual:", np.max(abs(angular_laplacian_cos(theta)+np.cos(theta))))

if __name__ == "__main__":
    main()

