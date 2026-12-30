import numpy as np


def test_legendre_norms():
    x = np.linspace(-1, 1, 10001)
    p0, p1, p2 = np.ones_like(x), x, 0.5 * (3 * x**2 - 1)
    assert np.isclose(np.trapezoid(p0 * p0, x), 2, atol=1e-5)
    assert np.isclose(np.trapezoid(p1 * p2, x), 0, atol=1e-5)

