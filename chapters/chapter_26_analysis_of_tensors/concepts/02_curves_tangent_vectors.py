"""Tangent vector of a curve on the unit circle."""
import numpy as np

def curve(t):
    return np.array([np.cos(t), np.sin(t)])

def tangent(t):
    return np.array([-np.sin(t), np.cos(t)])

def main():
    t = np.pi / 4
    print("gamma(t):", curve(t))
    print("gamma dot(t):", tangent(t))
    print("Orthogonality gamma dot gamma_dot:", np.dot(curve(t), tangent(t)))

if __name__ == "__main__":
    main()
