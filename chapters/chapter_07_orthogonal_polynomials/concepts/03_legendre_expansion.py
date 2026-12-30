"""Approximate exp(x) using a finite Legendre expansion."""

import numpy as np

from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path


def main():
    x = np.linspace(-1, 1, 10001)
    path = Path(__file__).with_name("01_legendre_recurrence.py")
    spec = spec_from_file_location("recurrence", path)
    module = module_from_spec(spec); spec.loader.exec_module(module)
    p = module.legendre_polynomials(6, x)
    target = np.exp(x)
    coefficients = np.array([(2 * n + 1) / 2 * np.trapezoid(target * polynomial, x) for n, polynomial in enumerate(p)])
    approximation = coefficients @ np.array(p)
    print("Coefficients:", coefficients)
    print("Maximum error:", np.max(abs(target - approximation)))


if __name__ == "__main__":
    main()

