"""Classify simple and higher-order poles and compute residues."""

import sympy as sp


def main():
    z = sp.symbols("z")
    functions = [(1 / (z - 1), 1), (sp.exp(z) / z**2, 0)]
    for function, point in functions:
        print("f(z) =", function, "at z =", point, "residue =", sp.residue(function, z, point))


if __name__ == "__main__":
    main()

