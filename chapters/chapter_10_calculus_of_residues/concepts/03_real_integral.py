"""Evaluate an improper real integral using the residue-theorem result."""

import numpy as np


def main():
    # Integral over the real line of 1/(x^2+a^2) is pi/a.
    a = 2.0
    x = np.linspace(-100, 100, 2_000_001)
    numerical = np.trapezoid(1 / (x**2 + a**2), x)
    residue_result = np.pi / a
    print("Numerical integral:", numerical)
    print("Residue-theorem result:", residue_result)
    print("Absolute error:", abs(numerical - residue_result))


if __name__ == "__main__":
    main()

