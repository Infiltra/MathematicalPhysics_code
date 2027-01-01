"""Orthogonality and Rayleigh quotients for sine eigenfunctions."""
import numpy as np

def inner_product(m: int, n: int) -> float:
    x = np.linspace(0.0, np.pi, 10001)
    return float(np.trapezoid(np.sin(m * x) * np.sin(n * x), x))

def main() -> None:
    print("<sin(x), sin(2x)>", inner_product(1, 2))
    print("<sin(x), sin(x)>", inner_product(1, 1))
    print("Eigenvalues for -y''=lambda y:", [1, 4, 9])

if __name__ == "__main__":
    main()
