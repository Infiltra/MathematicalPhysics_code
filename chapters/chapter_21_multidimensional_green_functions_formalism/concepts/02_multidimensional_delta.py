"""A normalized two-dimensional Gaussian approaches a delta distribution."""
import numpy as np

def gaussian_delta(x, y, sigma):
    return np.exp(-(x*x + y*y) / (2 * sigma*sigma)) / (2 * np.pi * sigma*sigma)

def main():
    grid = np.linspace(-4, 4, 801)
    x, y = np.meshgrid(grid, grid)
    density = gaussian_delta(x, y, 0.25)
    print("Approximate delta mass:", np.trapezoid(np.trapezoid(density, grid, axis=1), grid))
    print("Peak:", density.max())

if __name__ == "__main__":
    main()
