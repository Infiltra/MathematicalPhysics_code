"""Numerically integrate 1/(z-z0) around a circle."""

import numpy as np


def main():
    samples = 100000
    theta = np.linspace(0, 2 * np.pi, samples, endpoint=False)
    radius = 2.0
    center = 0.5 + 0.2j
    z = center + radius * np.exp(1j * theta)
    dz = 1j * radius * np.exp(1j * theta) * (2 * np.pi / samples)
    integral = np.sum(dz / (z - center))
    print("Contour integral:", integral)
    print("Expected 2 pi i:", 2j * np.pi)


if __name__ == "__main__":
    main()

