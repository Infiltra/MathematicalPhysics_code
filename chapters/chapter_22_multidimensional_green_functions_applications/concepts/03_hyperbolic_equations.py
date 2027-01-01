"""Traveling-wave solutions of the one-dimensional wave equation."""
import numpy as np

def traveling_wave(x, t, speed=2.0):
    return np.sin(x - speed * t)

def main():
    x = np.linspace(0, 2 * np.pi, 1000)
    shift = traveling_wave(x, 0.5)
    print("Wave amplitude range:", shift.min(), shift.max())
    print("Wave speed:", 2.0)

if __name__ == "__main__":
    main()
