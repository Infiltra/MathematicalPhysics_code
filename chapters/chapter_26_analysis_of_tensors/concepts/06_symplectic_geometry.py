"""Hamiltonian flow preserves the canonical symplectic form."""
import numpy as np

def oscillator_flow(time, frequency=1.0):
    return np.array([[np.cos(frequency * time), np.sin(frequency * time)], [-np.sin(frequency * time), np.cos(frequency * time)]])

def main():
    omega = np.array([[0.0, 1.0], [-1.0, 0.0]])
    flow = oscillator_flow(0.7)
    print("Symplectic preservation residual:", np.linalg.norm(flow.T @ omega @ flow - omega))

if __name__ == "__main__":
    main()
