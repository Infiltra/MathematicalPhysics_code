"""The differential is the Jacobian linear map."""
import numpy as np

def map_and_jacobian(point):
    x, y = point
    return np.array([x*x - y*y, 2*x*y]), np.array([[2*x, -2*y], [2*y, 2*x]])

def main():
    value, jacobian = map_and_jacobian((1.0, 2.0))
    print("Complex-square map F(1,2):", value)
    print("Jacobian dF:\n", jacobian)

if __name__ == "__main__":
    main()
