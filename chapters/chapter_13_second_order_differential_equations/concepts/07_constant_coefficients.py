"""Classify constant-coefficient ODEs through characteristic roots."""
import numpy as np

def characteristic_roots(a: float, b: float) -> np.ndarray:
    return np.roots([1.0, a, b])

def main() -> None:
    roots = characteristic_roots(2.0, 5.0)
    print("r^2 + 2r + 5 = 0")
    print("Roots:", roots)
    print("Solution type: exponentially damped oscillation")

if __name__ == "__main__":
    main()
