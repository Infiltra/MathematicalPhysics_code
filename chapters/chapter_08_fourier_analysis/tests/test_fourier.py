import numpy as np


def test_fft_recovers_frequencies():
    rate = 500
    time = np.arange(0, 1, 1 / rate)
    signal = np.sin(2 * np.pi * 40 * time) + 0.5 * np.sin(2 * np.pi * 90 * time)
    frequencies = np.fft.rfftfreq(len(time), 1 / rate)
    spectrum = abs(np.fft.rfft(signal))
    peaks = set(np.round(frequencies[np.argsort(spectrum)[-2:]]).astype(int))
    assert peaks == {40, 90}

