"""Unitary representation of a compact rotation group."""
import numpy as np

def main():
    angle = 0.9
    unitary = np.diag([np.exp(1j * angle), np.exp(-1j * angle)])
    print("U dagger U-I residual:", np.linalg.norm(unitary.conj().T @ unitary - np.eye(2)))
    print("Character:", np.trace(unitary))

if __name__ == "__main__":
    main()
