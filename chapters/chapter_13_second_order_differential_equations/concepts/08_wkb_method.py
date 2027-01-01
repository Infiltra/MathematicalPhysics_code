"""WKB phase and amplitude for y''+k(x)^2 y=0."""
import numpy as np

def wkb_phase(x: np.ndarray) -> np.ndarray:
    k = np.sqrt(x)
    return np.concatenate(([0.0], np.cumsum((k[:-1] + k[1:]) * np.diff(x) / 2)))

def main() -> None:
    x = np.linspace(0.1, 4.0, 1000)
    k = np.sqrt(x)
    print("WKB phase at x=4:", wkb_phase(x)[-1])
    print("WKB amplitude at x=4:", (1 / np.sqrt(k))[-1])

if __name__ == "__main__":
    main()
