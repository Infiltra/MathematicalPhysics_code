"""Metric tensors turn coordinates into inner products."""
import numpy as np

def inner_product(metric, v, w):
    return float(v @ metric @ w)

def main():
    metric = np.array([[2., 0.5], [0.5, 1.]])
    v, w = np.array([1., 2.]), np.array([-1., 3.])
    print("g(v,w)=", inner_product(metric, v, w))
    print("Metric eigenvalues:", np.linalg.eigvalsh(metric))

if __name__ == "__main__":
    main()
