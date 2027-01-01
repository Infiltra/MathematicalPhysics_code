"""Energy conservation for the harmonic oscillator."""
import numpy as np

def oscillator(t: np.ndarray, omega: float = 2.0) -> tuple[np.ndarray, np.ndarray]:
    return np.cos(omega * t), -omega * np.sin(omega * t)

def main() -> None:
    t = np.linspace(0.0, 2 * np.pi, 1000)
    y, velocity = oscillator(t)
    energy = 0.5 * (velocity**2 + 4 * y**2)
    print("Energy variation:", float(energy.max() - energy.min()))

if __name__ == "__main__":
    main()
