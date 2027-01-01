"""A separated harmonic solution on a rectangular strip."""
import numpy as np

def rectangular_mode(x, y, mode=1):
    return np.sin(mode * np.pi * x) * np.sinh(mode * np.pi * y)

def main():
    x, y = np.linspace(0, 1, 101), np.linspace(0, 1, 101)
    field = rectangular_mode(x[:, None], y[None, :])
    laplace = np.gradient(np.gradient(field, x, axis=0), x, axis=0) + np.gradient(np.gradient(field, y, axis=1), y, axis=1)
    print("Separated field shape:", field.shape)
    print("Interior Laplacian residual:", np.max(np.abs(laplace[2:-2, 2:-2])))

if __name__ == "__main__":
    main()
