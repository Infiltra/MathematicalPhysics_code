import numpy as np


def test_l2_norm_is_finite_for_inverse_sequence():
    sequence = 1 / np.arange(1, 10001, dtype=float)
    assert np.isfinite(np.vdot(sequence, sequence))

