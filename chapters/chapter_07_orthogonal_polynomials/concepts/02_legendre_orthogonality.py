"""Numerically verify Legendre orthogonality on [-1, 1]."""

import numpy as np

from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path


def main():
    x = np.linspace(-1, 1, 10001)
    path = Path(__file__).with_name("01_legendre_recurrence.py")
    spec = spec_from_file_location("recurrence", path)
    module = module_from_spec(spec); spec.loader.exec_module(module)
    p = module.legendre_polynomials(4, x)
    gram = np.array([[np.trapezoid(a * b, x) for b in p] for a in p])
    expected = np.diag([2 / (2 * n + 1) for n in range(5)])
    print("Numerical Gram matrix:\n", gram)
    print("Orthogonal?", np.allclose(gram, expected, atol=1e-5))


if __name__ == "__main__":
    main()

