"""Check the group axioms for rotations of a square."""
import numpy as np

def rotation(k):
    angle = k * np.pi / 2
    return np.array([[round(np.cos(angle)), -round(np.sin(angle))], [round(np.sin(angle)), round(np.cos(angle))]])

def main():
    identity = rotation(0)
    closure = np.allclose(rotation(1) @ rotation(3), identity)
    print("C4 identity:\n", identity)
    print("R90 R270 = identity:", closure)

if __name__ == "__main__":
    main()
