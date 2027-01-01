"""Indicial equation at the regular singular point x=0."""
import numpy as np

def indicial_roots(a: float, b: float) -> np.ndarray:
    return np.roots([1.0, a - 1.0, b])

def main() -> None:
    print("Indicial roots:", indicial_roots(0.0, -0.25))

if __name__ == "__main__":
    main()
