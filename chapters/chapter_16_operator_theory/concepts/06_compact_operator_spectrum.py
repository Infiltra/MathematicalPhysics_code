"""Nonzero eigenvalues of a compact diagonal operator accumulate at zero."""
import numpy as np

def eigenvalues(count: int) -> np.ndarray:
    return 1 / np.arange(1, count + 1, dtype=float)

def main() -> None:
    values = eigenvalues(1000)
    print("Largest eigenvalue:", values[0])
    print("1000th eigenvalue:", values[-1])

if __name__ == "__main__":
    main()
