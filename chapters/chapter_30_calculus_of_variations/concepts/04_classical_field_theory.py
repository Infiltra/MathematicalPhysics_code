"""A discretised scalar-field action with a kinetic and gradient term."""
import numpy as np

def field_action(field, spacing):
    gradient = np.gradient(field, spacing)
    return float(np.trapezoid(0.5 * gradient**2 - 0.5 * field**2, dx=spacing))

def main():
    x = np.linspace(0, 2 * np.pi, 1001)
    field = np.sin(x)
    print("Scalar-field action:", field_action(field, x[1] - x[0]))
    print("Stationary action yields the field Euler-Lagrange equation.")

if __name__ == "__main__":
    main()
