"""Project a function onto the Dirichlet sine eigenbasis."""
import numpy as np

def sine_coefficients(f, modes=8):
    x = np.linspace(0.0, np.pi, 10001)
    return np.array([2 / np.pi * np.trapezoid(f(x) * np.sin(n * x), x) for n in range(1, modes + 1)])

def main():
    coefficients = sine_coefficients(lambda x: x, 6)
    print("Sine coefficients of f(x)=x:", coefficients)

if __name__ == "__main__":
    main()
