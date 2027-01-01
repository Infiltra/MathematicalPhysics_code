"""Convolve a one-dimensional Green kernel with a forcing function."""
import numpy as np

def green(x, xi):
    return np.minimum(x, xi) * (1 - np.maximum(x, xi))

def solve_forcing(x):
    kernel = green(x[:, None], x[None, :])
    return np.trapezoid(kernel * np.ones_like(x)[None, :], x, axis=1)

def main():
    x = np.linspace(0, 1, 1001)
    solution = solve_forcing(x)
    exact = x * (1 - x) / 2
    print("Maximum error for -y''=1:", np.max(abs(solution - exact)))

if __name__ == "__main__":
    main()
