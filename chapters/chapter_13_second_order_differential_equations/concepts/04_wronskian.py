"""Wronskian and linear independence for two solutions."""
import numpy as np

def wronskian(x: np.ndarray) -> np.ndarray:
    y1, y2 = np.exp(x), np.exp(-x)
    return y1 * (-y2) - y2 * y1

def main() -> None:
    values = wronskian(np.linspace(-1.0, 1.0, 100))
    print("W(e^x,e^-x) =", values[0], "(constant)")
    print("Variation:", float(values.max() - values.min()))

if __name__ == "__main__":
    main()
