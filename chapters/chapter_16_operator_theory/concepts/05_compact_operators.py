"""Finite-rank approximations of a compact diagonal operator."""
import numpy as np

def truncation_error(rank: int, singular_values: np.ndarray) -> float:
    return float(np.sqrt(np.sum(singular_values[rank:] ** 2)))

def main() -> None:
    singular_values = 1 / np.arange(1, 21, dtype=float)
    for rank in (1, 2, 5, 10):
        print(f"rank {rank} Hilbert-Schmidt tail:", truncation_error(rank, singular_values))

if __name__ == "__main__":
    main()
