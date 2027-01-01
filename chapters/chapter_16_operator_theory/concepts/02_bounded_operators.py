"""Operator norm and the boundedness inequality in finite dimensions."""
import numpy as np

def operator_norm(matrix: np.ndarray) -> float:
    return float(np.linalg.svd(matrix, compute_uv=False)[0])

def main() -> None:
    matrix, vector = np.array([[1.0, 2.0], [0.0, 1.0]]), np.array([1.0, -2.0])
    norm = operator_norm(matrix)
    print("||A||_2:", norm)
    print("||Av|| <= ||A||||v||:", np.linalg.norm(matrix @ vector), norm * np.linalg.norm(vector))

if __name__ == "__main__":
    main()
