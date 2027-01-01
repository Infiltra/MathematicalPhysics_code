"""Green's identity for the one-dimensional second derivative."""
import numpy as np

def inner_product(f: np.ndarray, g: np.ndarray, x: np.ndarray) -> float:
    return float(np.trapezoid(f * g, x))

def main() -> None:
    x = np.linspace(0.0, 1.0, 5001)
    u, v = x * (1 - x), x**2 * (1 - x)
    uxx, vxx = np.gradient(np.gradient(u, x), x), np.gradient(np.gradient(v, x), x)
    defect = inner_product(u, vxx, x) - inner_product(uxx, v, x)
    print("<u,v''>-<u'',v> (boundary term):", defect)

if __name__ == "__main__":
    main()
