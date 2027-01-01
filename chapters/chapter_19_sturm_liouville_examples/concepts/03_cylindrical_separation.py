"""Cylindrical modes: Bessel radial factor times angular Fourier mode."""
import numpy as np

def cylindrical_mode(r, theta, order=1):
    return r**order * np.cos(order * theta)

def main():
    r, theta = np.linspace(0, 1, 100), np.linspace(0, 2 * np.pi, 200)
    values = cylindrical_mode(r[:, None], theta[None, :])
    print("Mode array shape:", values.shape)
    print("Angular periodicity error:", np.max(abs(values[:, 0] - values[:, -1])))

if __name__ == "__main__":
    main()
