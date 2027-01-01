"""Regression tests for the cross-chapter learning artifacts."""

import numpy as np

from capstones.wave_equation_pipeline import sine_coefficients, wave_solution
from scripts.convergence_study import euler_error, sine_series_error


def test_flagship_capstone_recovers_initial_modes():
    grid = np.linspace(0.0, np.pi, 1001)
    coefficients = sine_coefficients(lambda x: np.sin(x) + 0.35 * np.sin(2 * x), 6, grid)
    assert np.allclose(coefficients[:2], [1.0, 0.35], atol=1e-5)
    assert np.max(abs(coefficients[2:])) < 1e-5


def test_wave_solution_is_zero_at_dirichlet_boundaries():
    grid = np.linspace(0.0, np.pi, 101)
    values = wave_solution(grid, 0.7, np.array([1.0, 0.35]))
    assert abs(values[0]) < 1e-12
    assert abs(values[-1]) < 1e-12


def test_numerical_errors_decrease_under_refinement():
    assert euler_error(0.05) < euler_error(0.1)
    assert sine_series_error(16) < sine_series_error(4)
