"""Metric length of a curve in a non-Euclidean coordinate metric."""
import numpy as np

def metric(x):
    return np.diag([1.0, 1.0 + x*x])

def main():
    t = np.linspace(0, 1, 1001)
    velocity = np.column_stack((np.ones_like(t), t))
    speed = np.array([np.sqrt(v @ metric(x) @ v) for x, v in zip(t, velocity)])
    print("Metric curve length:", np.trapezoid(speed, t))

if __name__ == "__main__":
    main()
