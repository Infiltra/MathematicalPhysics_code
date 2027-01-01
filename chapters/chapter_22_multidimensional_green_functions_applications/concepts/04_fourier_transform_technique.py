"""Fourier differentiation: the second derivative becomes -k² times the transform."""
import numpy as np

def main():
    n = 1024
    x = np.linspace(0, 2 * np.pi, n, endpoint=False)
    signal = np.sin(5 * x)
    spectrum = np.fft.fft(signal)
    frequencies = np.fft.fftfreq(n, d=1 / n)
    dominant = np.argmax(abs(spectrum[1:n // 2])) + 1
    print("Dominant Fourier mode:", frequencies[dominant])
    print("Spectral derivative multiplier:", -(frequencies[dominant] ** 2))

if __name__ == "__main__":
    main()
