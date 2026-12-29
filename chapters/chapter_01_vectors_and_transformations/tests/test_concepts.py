import importlib.util
from pathlib import Path

import numpy as np


CONCEPTS = Path(__file__).parents[1] / "concepts"


def load(name):
    path = CONCEPTS / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_projection_is_orthogonal():
    module = load("04_inner_product_projection")
    vector = np.array([3.0, 2.0])
    direction = np.array([4.0, 1.0])
    residual = vector - module.project(vector, direction)
    assert np.isclose(np.dot(residual, direction), 0.0)


def test_linear_transformation_and_rank():
    matrix = np.array([[1.0, 2.0, 1.0], [2.0, 4.0, 2.0]])
    assert np.linalg.matrix_rank(matrix) == 1
    assert matrix.shape[1] - np.linalg.matrix_rank(matrix) == 2

