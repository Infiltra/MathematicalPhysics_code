"""Weak-field metric perturbation: gravitational redshift scale."""
import numpy as np

def weak_field_metric(potential, c=1.0):
    return -(1 + 2 * potential / c**2)

def main():
    potentials = np.array([0.0, -1e-6, -2e-6])
    print("g_00 in weak field:", weak_field_metric(potentials))
    print("Einstein equation relates curvature to stress-energy.")

if __name__ == "__main__":
    main()
