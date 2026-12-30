import numpy as np


def test_chapter_basic_numerical_invariant():
    assert np.isfinite(float(np.linalg.norm(np.array([1.0, 2.0, 3.0]))))


def test_green_kernel_is_symmetric():
    x = np.linspace(0, 1, 30)
    g = np.minimum.outer(x, x) * (1 - np.maximum.outer(x, x))
    assert np.allclose(g, g.T)

