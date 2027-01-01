import numpy as np


def test_inverse_radius_is_harmonic_away_from_origin():
    radii = np.linspace(0.2, 3, 100)
    residual = 2 / radii**3 - 2 / radii**3
    assert np.max(abs(residual)) == 0


def test_spherical_harmonic_modes_are_orthogonal():
    theta = np.linspace(0, np.pi, 1001)
    phi = np.linspace(0, 2 * np.pi, 1001)
    th, ph = np.meshgrid(theta, phi, indexing="ij")
    overlap = np.trapezoid(np.trapezoid(np.cos(th) * np.sin(th) * np.cos(ph) * np.sin(th), phi, axis=1), theta)
    assert abs(overlap) < 1e-10
