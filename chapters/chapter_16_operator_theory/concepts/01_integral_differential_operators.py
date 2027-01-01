"""Compare a Green integral operator with its differential equation."""
import numpy as np

def green_operator(x: np.ndarray, u: np.ndarray) -> np.ndarray:
    return np.trapezoid(np.minimum.outer(x, x) * u[None, :], x, axis=1)

def main() -> None:
    x = np.linspace(0.0, 1.0, 1001)
    result = green_operator(x, np.ones_like(x))
    exact = x - x**2 / 2
    print("Green operator K1 at x=1:", result[-1])
    print("Maximum quadrature error:", np.max(abs(result - exact)))

if __name__ == "__main__":
    main()
