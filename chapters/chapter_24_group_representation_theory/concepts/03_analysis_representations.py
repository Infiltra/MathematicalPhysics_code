"""Project a vector onto invariant eigenspaces of a rotation representation."""
import numpy as np

def main():
    matrix = np.diag([2.0, 2.0, 5.0])
    vector = np.array([1.0, -1.0, 3.0])
    project_two = np.diag([1.0, 1.0, 0.0]) @ vector
    print("Projection onto eigenspace lambda=2:", project_two)
    print("Reconstruction:", matrix @ vector)

if __name__ == "__main__":
    main()
