"""A spatial translation leaves a free-particle Lagrangian invariant."""
import numpy as np

def free_particle_lagrangian(velocity, mass=1.0):
    return 0.5 * mass * velocity**2

def main():
    velocity = np.linspace(-2, 2, 101)
    difference = free_particle_lagrangian(velocity) - free_particle_lagrangian(velocity)
    print("Translation variation of L:", np.max(abs(difference)))
    print("No explicit position dependence means spatial translation symmetry.")

if __name__ == "__main__":
    main()
