"""Euler's integral representation of the Gauss hypergeometric function."""
import math
import numpy as np

def euler_2f1(a: float, b: float, c: float, z: float) -> float:
    x = np.linspace(0.0, 1.0, 200_001)
    integrand = x ** (b - 1) * (1 - x) ** (c - b - 1) * (1 - z * x) ** (-a)
    beta = math.gamma(b) * math.gamma(c - b) / math.gamma(c)
    return float(np.trapezoid(integrand, x) / beta)

def main() -> None:
    print("Euler integral 2F1(1,1;2;0.3):", euler_2f1(1, 1, 2, 0.3))

if __name__ == "__main__":
    main()
