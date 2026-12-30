import numpy as np


def test_normalized_gaussian_delta_sequence():
    x = np.linspace(-5, 5, 100000)
    width = 0.2
    delta = np.exp(-(x / width) ** 2) / (np.sqrt(np.pi) * width)
    assert np.isclose(np.trapezoid(delta, x), 1, atol=1e-4)

