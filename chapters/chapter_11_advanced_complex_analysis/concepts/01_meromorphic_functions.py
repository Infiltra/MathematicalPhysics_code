"""Locate poles and calculate residues of a rational meromorphic function."""
import numpy as np

def rational_function(z):
    return 1 / (z * z + 1)

def residues_at_poles():
    return {1j: 1 / (2j), -1j: -1 / (2j)}

def main():
    print("Poles:", (1j, -1j))
    print("Residues:", residues_at_poles())
    print("f(1) =", rational_function(1))

if __name__ == "__main__":
    main()

