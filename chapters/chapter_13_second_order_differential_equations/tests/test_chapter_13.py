import numpy as np


def test_chapter_basic_numerical_invariant():
    assert np.isfinite(float(np.linalg.norm(np.array([1.0, 2.0, 3.0]))))


def test_euler_growth_step():
    y = 1.0
    for _ in range(100):
        y += 0.01*y
    assert y > 2.0

