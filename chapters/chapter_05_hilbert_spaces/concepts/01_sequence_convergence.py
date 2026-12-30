"""Compare a convergent sequence with a non-convergent sequence."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    n = np.arange(1, 80)
    convergent = 1 / n
    oscillating = (-1.0) ** n
    print("Last value of 1/n:", convergent[-1])
    print("Distance between consecutive 1/n values:", abs(convergent[-1] - convergent[-2]))

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(n, convergent, label="1/n")
    ax.plot(n, oscillating, label="(-1)^n")
    ax.axhline(0, color="0.4", linewidth=0.8)
    ax.set_xlabel("n")
    ax.set_title("Convergence in a metric space")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

