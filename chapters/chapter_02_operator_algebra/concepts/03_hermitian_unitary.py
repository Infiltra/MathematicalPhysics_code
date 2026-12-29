"""Check Hermitian and unitary properties and their geometric consequences."""

import numpy as np


def main():
    hermitian = np.array([[2.0, 1.0 - 2.0j], [1.0 + 2.0j, 3.0]])
    unitary = np.array([[0.0, 1.0j], [1.0j, 0.0]])
    vector = np.array([1.0 + 1.0j, 2.0 - 0.5j])

    print("Hermitian?", np.allclose(hermitian, hermitian.conj().T))
    print("Unitary?", np.allclose(unitary.conj().T @ unitary, np.eye(2)))
    print("<v, H v> =", np.vdot(vector, hermitian @ vector))
    print("||v||     =", np.linalg.norm(vector))
    print("||Uv||    =", np.linalg.norm(unitary @ vector))


if __name__ == "__main__":
    main()

