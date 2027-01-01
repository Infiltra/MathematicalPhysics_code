"""Character orthogonality for the irreducible characters of C3."""
import numpy as np

def main():
    roots = np.exp(2j * np.pi / 3)
    characters = np.array([[1, 1, 1], [1, roots, roots**2], [1, roots**2, roots]])
    gram = characters @ characters.conj().T / 3
    print("Character Gram matrix:\n", np.round(gram, 8))

if __name__ == "__main__":
    main()
