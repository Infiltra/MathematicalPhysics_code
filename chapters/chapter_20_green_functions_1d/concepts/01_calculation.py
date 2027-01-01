"""Dirichlet Green function for -d²/dx² on [0,1]."""
import numpy as np

def green(x, xi):
    return np.minimum(x, xi) * (1 - np.maximum(x, xi))

def main():
    x, xi = np.linspace(0, 1, 10001), 0.4
    values = green(x, xi)
    print("G(xi,xi)=", green(np.array([xi]), xi)[0])
    print("Boundary values:", values[0], values[-1])

if __name__ == "__main__":
    main()
