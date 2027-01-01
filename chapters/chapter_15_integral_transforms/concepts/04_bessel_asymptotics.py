"""Large-z asymptotic approximation for the Bessel function J_n."""
import numpy as np

def asymptotic_j(order: int, z: float) -> float:
    return float(np.sqrt(2 / (np.pi * z)) * np.cos(z - order * np.pi / 2 - np.pi / 4))

def main() -> None:
    for z in (10.0, 50.0, 100.0):
        print(f"J_1({z:g}) asymptotic estimate:", asymptotic_j(1, z))

if __name__ == "__main__":
    main()
