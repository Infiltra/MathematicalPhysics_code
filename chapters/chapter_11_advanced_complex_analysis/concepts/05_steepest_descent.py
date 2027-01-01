"""Illustrate the saddle-point approximation for a Gaussian integral."""
import numpy as np

def gaussian_integral(lam, points=200_001):
    x = np.linspace(-4, 4, points)
    return np.trapezoid(np.exp(-lam*x*x), x)

def main():
    lam = 5.0
    numerical = gaussian_integral(lam)
    asymptotic = np.sqrt(np.pi/lam)
    print("Numerical:", numerical, "saddle-point:", asymptotic, "error:", abs(numerical-asymptotic))

if __name__ == "__main__":
    main()

