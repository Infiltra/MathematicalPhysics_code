"""State-space form of a second-order linear ODE."""
import numpy as np

def state_matrix(p: float, q: float) -> np.ndarray:
    return np.array([[0.0, 1.0], [-q, -p]])

def main() -> None:
    matrix = state_matrix(2.0, 5.0)
    print("y'' + p y' + q y = 0")
    print("State matrix:\n", matrix)
    print("Characteristic roots:", np.linalg.eigvals(matrix))

if __name__ == "__main__":
    main()
