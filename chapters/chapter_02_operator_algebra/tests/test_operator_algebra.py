import importlib.util
from pathlib import Path

import numpy as np


def load(name):
    path = Path(__file__).parents[1] / "concepts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_projection_is_idempotent():
    module = load("04_projection_operators")
    p = module.projection([1, 2])
    assert np.allclose(p @ p, p)


def test_unitary_preserves_norm():
    u = np.array([[0.0, 1.0j], [1.0j, 0.0]])
    v = np.array([1 + 1j, 2 - 0.5j])
    assert np.isclose(np.linalg.norm(u @ v), np.linalg.norm(v))

