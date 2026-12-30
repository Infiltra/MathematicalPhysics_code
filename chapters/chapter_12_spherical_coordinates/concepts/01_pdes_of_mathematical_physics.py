"""Executable demonstration: PDEs of mathematical physics."""

import numpy as np


def main():
    print("PDEs of mathematical physics")
    print("nabla^2 u=0")
    r=np.linspace(0.1,3,1000); harmonic=1/r; print('Sample radial harmonic values:', harmonic[:3])


if __name__ == "__main__":
    main()

