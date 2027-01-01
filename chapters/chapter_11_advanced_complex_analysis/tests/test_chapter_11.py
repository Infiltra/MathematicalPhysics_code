import math

import numpy as np


def test_beta_gamma_identity():
    x, y = 2.5, 3.0
    t = np.linspace(0, 1, 100_001)
    numerical = np.trapezoid(t ** (x - 1) * (1 - t) ** (y - 1), t)
    exact = math.gamma(x) * math.gamma(y) / math.gamma(x + y)
    assert np.isclose(numerical, exact, atol=1e-6)


def test_geometric_series_continuation():
    z = 0.8
    partial = sum(z**n for n in range(60))
    assert abs(partial - 1 / (1 - z)) < 1e-5
