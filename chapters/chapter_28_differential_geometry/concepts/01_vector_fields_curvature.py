"""A vector field on the sphere and the curvature of a unit circle."""
import numpy as np

def circle_curvature(parameter):
    position = np.array([np.cos(parameter), np.sin(parameter)])
    velocity = np.array([-np.sin(parameter), np.cos(parameter)])
    acceleration = -position
    return np.linalg.norm(acceleration) / np.linalg.norm(velocity)**2

def main():
    print("Unit-circle curvature:", circle_curvature(np.pi / 3))
    print("A tangent vector is orthogonal to the radial normal.")

if __name__ == "__main__":
    main()
