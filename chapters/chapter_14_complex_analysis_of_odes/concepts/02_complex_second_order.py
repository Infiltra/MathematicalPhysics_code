"""Complex exponential modes solve a second-order constant ODE."""
import numpy as np

def mode(z: np.ndarray, lam: complex) -> np.ndarray:
    return np.exp(lam * z)

def main() -> None:
    lam, z = -1.0 + 0j, np.linspace(0.0, 1.0, 500)
    y = mode(z, lam)
    residual = (lam**2 + 3 * lam + 2) * y
    print("Residual norm for y''+3y'+2y=0:", np.linalg.norm(residual))
    print("Characteristic roots:", np.roots([1, 3, 2]))

if __name__ == "__main__":
    main()
