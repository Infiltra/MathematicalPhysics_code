"""The Dirichlet Laplacian has a compact resolvent."""
import numpy as np

def dirichlet_eigenvalues(count: int) -> np.ndarray:
    return (np.arange(1, count + 1) * np.pi) ** 2

def main() -> None:
    eigenvalues = dirichlet_eigenvalues(100)
    values = 1 / (1 + eigenvalues)
    print("First Dirichlet eigenvalues:", eigenvalues[:4])
    print("100th resolvent singular value:", values[-1])

if __name__ == "__main__":
    main()
