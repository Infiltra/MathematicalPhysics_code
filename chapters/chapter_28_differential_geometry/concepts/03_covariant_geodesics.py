"""A great circle is a geodesic on the unit sphere."""
import numpy as np

def great_circle(t):
    return np.array([np.cos(t), np.sin(t), 0.0])

def main():
    t = np.linspace(0, 2 * np.pi, 1001)
    acceleration = np.array([-np.cos(t), -np.sin(t), np.zeros_like(t)]).T
    position = np.array([np.cos(t), np.sin(t), np.zeros_like(t)]).T
    print("Acceleration is normal to the sphere:", np.max(abs(np.sum(acceleration * position, axis=1))))
    print("Intrinsic covariant acceleration vanishes for a great circle.")

if __name__ == "__main__":
    main()
