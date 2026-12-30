"""Generate Legendre polynomials with Bonnet's recurrence."""

import numpy as np
import matplotlib.pyplot as plt


def legendre_polynomials(order, x):
    values = [np.ones_like(x)]
    if order == 0:
        return values
    values.append(x.copy())
    for n in range(1, order):
        values.append(((2 * n + 1) * x * values[-1] - n * values[-2]) / (n + 1))
    return values


def main():
    x = np.linspace(-1, 1, 600)
    polynomials = legendre_polynomials(4, x)
    for n, polynomial in enumerate(polynomials):
        print(f"P_{n}(0) = {polynomial[len(x)//2]:.3f}")
    for n, polynomial in enumerate(polynomials):
        plt.plot(x, polynomial, label=f"P{n}")
    plt.title("Legendre polynomials from recurrence")
    plt.grid(alpha=0.25)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()

