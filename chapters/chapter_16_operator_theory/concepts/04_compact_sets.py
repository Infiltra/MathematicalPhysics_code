"""A bounded sequence in [0,1], illustrating compactness of the interval."""
import numpy as np

def sequence(n: int) -> np.ndarray:
    return 0.5 + 0.5 * np.sin(np.arange(1, n + 1) * np.sqrt(2))

def main() -> None:
    values = sequence(10000)
    print("Sequence range:", values.min(), values.max())
    print("Every sequence in [0,1] has a convergent subsequence.")

if __name__ == "__main__":
    main()
