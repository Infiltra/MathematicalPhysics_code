"""Picard iteration for y'=y, y(0)=1."""
import numpy as np

def picard_iteration(x: np.ndarray, iterations: int) -> np.ndarray:
    y = np.ones_like(x)
    for _ in range(iterations):
        y = 1.0 + np.concatenate(([0.0], np.cumsum((y[:-1] + y[1:]) * np.diff(x) / 2)))
    return y

def main() -> None:
    x = np.linspace(0.0, 1.0, 1001)
    y = picard_iteration(x, 8)
    print("Picard approximation at x=1:", y[-1])
    print("Exact exp(1):", np.e)

if __name__ == "__main__":
    main()
