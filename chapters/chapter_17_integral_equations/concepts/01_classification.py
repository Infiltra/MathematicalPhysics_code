"""Classify Volterra and Fredholm equations by integration domain."""
import numpy as np

def volterra_operator(x: np.ndarray, u: np.ndarray) -> np.ndarray:
    values = np.zeros_like(x)
    for i in range(1, len(x)):
        values[i] = np.trapezoid(u[: i + 1], x[: i + 1])
    return values

def main() -> None:
    x = np.linspace(0.0, 1.0, 1001)
    print("Volterra K1 at x=1:", volterra_operator(x, np.ones_like(x))[-1])
    print("Fredholm equations integrate over a fixed interval [a,b].")

if __name__ == "__main__":
    main()
