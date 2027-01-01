"""Euler-Lagrange equation for the shortest path in the plane."""
import numpy as np

def action(path, x):
    derivative = np.gradient(path, x)
    return float(np.trapezoid(np.sqrt(1 + derivative**2), x))

def main():
    x = np.linspace(0, 1, 1001)
    straight = x
    perturbed = x + 0.1 * np.sin(np.pi * x)
    print("Straight-path action:", action(straight, x))
    print("Perturbed-path action:", action(perturbed, x))

if __name__ == "__main__":
    main()
