"""An analytic complex ODE: y'=a y has the entire solution exp(a z)."""
import numpy as np

def complex_solution(z: np.ndarray, a: complex = 1 + 0.5j) -> np.ndarray:
    return np.exp(a * z)

def main() -> None:
    z, h, a = 1.0 + 1.0j, 1e-5, 1 + 0.5j
    derivative = (complex_solution(np.array([z + h]))[0] - complex_solution(np.array([z - h]))[0]) / (2 * h)
    residual = abs(derivative - a * complex_solution(np.array([z]))[0])
    print("Complex derivative residual:", residual)

if __name__ == "__main__":
    main()
