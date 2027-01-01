"""Approximate the Dirichlet Green function by sine eigenfunctions."""
import numpy as np

def green_series(x, xi, modes=50):
    return sum(2 / np.pi * np.sin(n * x) * np.sin(n * xi) / n**2 for n in range(1, modes + 1))

def main():
    x, xi = np.linspace(0, np.pi, 1000), 1.0
    approximation = green_series(x, xi)
    print("Series range:", approximation.min(), approximation.max())
    print("Modes used:", 50)

if __name__ == "__main__":
    main()
