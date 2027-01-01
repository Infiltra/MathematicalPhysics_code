"""First-order perturbation of a simple eigenvalue."""
import numpy as np

def main():
    base = np.diag([1.0, 2.0, 4.0])
    perturbation = np.diag([0.5, -1.0, 2.0])
    epsilon = 1e-3
    numerical = np.linalg.eigvalsh(base + epsilon * perturbation)
    first_order = np.diag(base) + epsilon * np.diag(perturbation)
    print("Numerical eigenvalues:", numerical)
    print("First-order prediction:", first_order)

if __name__ == "__main__":
    main()
