"""The standard two-dimensional representation of C4."""
import numpy as np

def rotation(k):
    angle = k * np.pi / 2
    return np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])

def main():
    defect = np.linalg.norm(rotation(1) @ rotation(3) - rotation(0))
    print("Representation law defect rho(1)rho(3)-rho(0):", defect)

if __name__ == "__main__":
    main()
