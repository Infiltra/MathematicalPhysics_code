import numpy as np


def test_chapter_basic_numerical_invariant():
    assert np.isfinite(float(np.linalg.norm(np.array([1.0, 2.0, 3.0]))))

