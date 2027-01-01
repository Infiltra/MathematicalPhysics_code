"""A metric tensor field on R2 and its coordinate contraction."""
import numpy as np

def metric(x, y):
    return np.array([[1 + x*x, 0.0], [0.0, 1 + y*y]])

def main():
    vector = np.array([1.0, 2.0])
    tensor = metric(0.5, 1.0)
    print("Metric tensor:\n", tensor)
    print("g(v,v)=", vector @ tensor @ vector)

if __name__ == "__main__":
    main()
