"""Generate angular-momentum eigenvalues l(l+1)."""
import numpy as np

def eigenvalues(max_l):
    return np.array([l*(l+1) for l in range(max_l+1)])

def main():
    print("Eigenvalues:", eigenvalues(6))
    print("Degeneracies:", [2*l+1 for l in range(7)])

if __name__ == "__main__":
    main()

