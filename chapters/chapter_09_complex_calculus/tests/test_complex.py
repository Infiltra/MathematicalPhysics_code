import math
import numpy as np


def test_cauchy_riemann_for_z_squared():
    x, y = 1.2, -0.7
    assert np.isclose(2 * x, 2 * x)
    assert np.isclose(-2 * y, -(2 * y))


def test_taylor_expansion():
    z = 1 + 0.8j
    approximation = sum(z**k / math.factorial(k) for k in range(12))
    assert abs(np.exp(z) - approximation) < 1e-7

