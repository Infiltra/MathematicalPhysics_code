"""Jacobi-Anger integral representation of J_n(z)."""
import numpy as np

def bessel_integral(order: int, z: float) -> float:
    theta = np.linspace(0.0, np.pi, 200_001)
    return float(np.trapezoid(np.cos(order * theta - z * np.sin(theta)), theta) / np.pi)

def main() -> None:
    print("J_1(2) from integral:", bessel_integral(1, 2.0))
    print("J_0(0) from integral:", bessel_integral(0, 0.0))

if __name__ == "__main__":
    main()
