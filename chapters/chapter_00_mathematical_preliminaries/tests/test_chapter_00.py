import numpy as np


def test_metric_distance_is_nonnegative():
    x = np.array([1.0, 2.0])
    y = np.array([3.0, 5.0])
    assert np.linalg.norm(x-y) >= 0


def test_induction_sum_formula():
    n = 100
    assert sum(range(1, n + 1)) == n * (n + 1) // 2
