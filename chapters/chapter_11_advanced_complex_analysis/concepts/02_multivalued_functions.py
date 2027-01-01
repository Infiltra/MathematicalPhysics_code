"""Show the branches of the complex logarithm."""
import numpy as np

def log_branch(z, branch=0):
    return np.log(abs(z)) + 1j * (np.angle(z) + 2 * np.pi * branch)

def main():
    branches = [log_branch(1j, k) for k in (-1, 0, 1)]
    print("Log branches at i:", branches)
    print("Adjacent difference:", branches[1] - branches[0])

if __name__ == "__main__":
    main()

