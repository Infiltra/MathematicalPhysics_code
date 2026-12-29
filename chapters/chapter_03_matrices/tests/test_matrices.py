import importlib.util
from pathlib import Path

import numpy as np


def load(name):
    path = Path(__file__).parents[1] / "concepts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_gram_schmidt_is_orthonormal():
    q = load("02_orthonormal_basis").gram_schmidt([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
    assert np.allclose(q @ q.T, np.eye(3))


def test_trace_is_similarity_invariant():
    a = np.array([[2.0, 1.0], [0.0, 3.0]])
    s = np.array([[1.0, 1.0], [1.0, -1.0]])
    assert np.isclose(np.trace(a), np.trace(np.linalg.inv(s) @ a @ s))

