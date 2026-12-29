import importlib.util
from pathlib import Path

import numpy as np


def load(name):
    path = Path(__file__).parents[1] / "concepts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_spectral_reconstruction():
    matrix = np.array([[3.0, 1.0], [1.0, 3.0]])
    values, vectors = np.linalg.eigh(matrix)
    reconstructed = sum(value * np.outer(vectors[:, i], vectors[:, i]) for i, value in enumerate(values))
    assert np.allclose(matrix, reconstructed)


def test_polar_decomposition():
    matrix = np.array([[1.0, -2.0], [2.0, 1.0]])
    q, h = load("04_polar_decomposition").polar_decomposition(matrix)
    assert np.allclose(q.T @ q, np.eye(2))
    assert np.allclose(matrix, q @ h)

