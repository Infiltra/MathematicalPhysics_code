"""An invariant solution obtained by averaging over a finite symmetry group."""
import numpy as np

def main():
    values = np.array([1.0, 3.0, 2.0, 4.0])
    rotations = np.array([np.roll(values, k) for k in range(4)])
    invariant = rotations.mean(axis=0)
    print("Group average:", invariant)
    print("Invariance residual:", np.linalg.norm(np.roll(invariant, 1) - invariant))

if __name__ == "__main__":
    main()
