import numpy as np


def test_chapter_basic_numerical_invariant():
    x = np.linspace(0, 1, 1000)
    assert np.isfinite(np.linalg.norm(np.sin(2 * np.pi * x)))

