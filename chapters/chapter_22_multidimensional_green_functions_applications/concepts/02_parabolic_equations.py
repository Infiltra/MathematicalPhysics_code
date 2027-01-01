"""Heat-equation mode decay: u_t = k u_xx."""
import numpy as np

def mode_amplitude(time, wavenumber=1, diffusivity=1):
    return np.exp(-diffusivity * wavenumber**2 * time)

def main():
    times = np.linspace(0, 2, 101)
    print("Initial/final amplitude:", mode_amplitude(times[0]), mode_amplitude(times[-1]))
    print("Decay factor at t=1:", mode_amplitude(1.0))

if __name__ == "__main__":
    main()
