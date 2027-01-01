"""A coordinate chart for the unit sphere away from its poles."""
import numpy as np

def sphere_chart(theta, phi):
    return np.array([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])

def main():
    point = sphere_chart(np.pi / 3, np.pi / 4)
    print("Sphere chart point:", point)
    print("Constraint |x|²-1:", np.dot(point, point) - 1)

if __name__ == "__main__":
    main()
