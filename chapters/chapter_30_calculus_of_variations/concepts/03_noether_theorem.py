"""Noether energy conservation for the harmonic oscillator."""
import numpy as np

def main():
    time = np.linspace(0, 2 * np.pi, 1000)
    position, velocity = np.cos(time), -np.sin(time)
    energy = 0.5 * (velocity**2 + position**2)
    print("Energy variation:", float(energy.max() - energy.min()))
    print("Time-translation symmetry produces conserved energy.")

if __name__ == "__main__":
    main()
