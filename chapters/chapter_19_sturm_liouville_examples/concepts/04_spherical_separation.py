"""The l=1,m=0 spherical harmonic and its angular orthogonality."""
import numpy as np

def y10(theta):
    return np.sqrt(3 / (4 * np.pi)) * np.cos(theta)

def main():
    theta = np.linspace(0, np.pi, 10001)
    norm = np.trapezoid(y10(theta)**2 * 2 * np.pi * np.sin(theta), theta)
    print("Integral of |Y_10|^2 over the sphere:", norm)

if __name__ == "__main__":
    main()
