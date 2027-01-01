"""Integral representation of 1F1 through a beta-weighted exponential."""
import math
import numpy as np

def euler_1f1(a: float, c: float, z: float) -> float:
    x = np.linspace(0.0, 1.0, 200_001)
    integrand = x ** (a - 1) * (1 - x) ** (c - a - 1) * np.exp(z * x)
    beta = math.gamma(a) * math.gamma(c - a) / math.gamma(c)
    return float(np.trapezoid(integrand, x) / beta)

def main() -> None:
    print("Euler integral 1F1(1;2;0.4):", euler_1f1(1, 2, 0.4))

if __name__ == "__main__":
    main()
