"""Verify the Gamma-Beta identity numerically."""
import math
import numpy as np

def beta_integral(x, y):
    t = np.linspace(0, 1, 100_001)
    return np.trapezoid(t**(x-1) * (1-t)**(y-1), t)

def main():
    x, y = 2.5, 3.0
    identity = math.gamma(x) * math.gamma(y) / math.gamma(x+y)
    numerical = beta_integral(x, y)
    print("Integral:", numerical, "identity:", identity, "error:", abs(numerical-identity))

if __name__ == "__main__":
    main()

