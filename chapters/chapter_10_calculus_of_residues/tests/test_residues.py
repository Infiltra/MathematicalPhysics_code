import numpy as np


def test_circle_integral():
    samples = 50000
    theta = np.linspace(0, 2 * np.pi, samples, endpoint=False)
    z = 2 * np.exp(1j * theta)
    dz = 2j * np.exp(1j * theta) * (2 * np.pi / samples)
    assert np.isclose(np.sum(dz / z), 2j * np.pi, atol=1e-5)

