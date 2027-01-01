"""Geodesic deviation on a sphere produces harmonic separation."""
import numpy as np

def separation(time, curvature=1.0):
    return np.cos(np.sqrt(curvature) * time)

def main():
    times = np.linspace(0, np.pi, 1000)
    print("Initial/final separation:", separation(times[0]), separation(times[-1]))
    print("Positive curvature focuses nearby geodesics.")

if __name__ == "__main__":
    main()
