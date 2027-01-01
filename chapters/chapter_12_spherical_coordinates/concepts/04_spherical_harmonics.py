"""Check orthogonality of two real spherical-harmonic modes."""
import numpy as np

def main():
    theta = np.linspace(0, np.pi, 1001)
    phi = np.linspace(0, 2*np.pi, 1001)
    th, ph = np.meshgrid(theta, phi, indexing="ij")
    y10 = np.cos(th)
    y11 = np.sin(th) * np.cos(ph)
    overlap = np.trapezoid(np.trapezoid(y10*y11*np.sin(th), phi, axis=1), theta)
    print("Sphere overlap <Y10,Y11>:", overlap)

if __name__ == "__main__":
    main()

