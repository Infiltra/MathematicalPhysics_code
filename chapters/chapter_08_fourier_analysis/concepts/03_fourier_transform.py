"""Use the FFT to inspect the frequency content of a sampled signal."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    sample_rate = 500
    time = np.arange(0, 1, 1 / sample_rate)
    signal = np.sin(2 * np.pi * 40 * time) + 0.5 * np.sin(2 * np.pi * 90 * time)
    frequencies = np.fft.rfftfreq(len(time), 1 / sample_rate)
    spectrum = abs(np.fft.rfft(signal)) / len(time)
    peaks = frequencies[np.argsort(spectrum)[-2:]]
    print("Dominant frequencies:", np.sort(peaks))

    plt.plot(frequencies, spectrum)
    plt.xlim(0, 150)
    plt.xlabel("frequency (Hz)")
    plt.ylabel("amplitude")
    plt.title("Discrete Fourier transform")
    plt.grid(alpha=0.25)
    plt.show()


if __name__ == "__main__":
    main()

