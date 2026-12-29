"""Build a projection operator onto a chosen direction."""

import numpy as np
import matplotlib.pyplot as plt


def projection(direction):
    unit = np.asarray(direction, dtype=float)
    unit = unit / np.linalg.norm(unit)
    return np.outer(unit, unit)


def main():
    p = projection([1.0, 2.0])
    vector = np.array([3.0, 1.0])
    projected = p @ vector
    print("P =\n", p)
    print("P^2 = P?", np.allclose(p @ p, p))
    print("P^T = P?", np.allclose(p.T, p))
    print("P(v) =", projected)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.quiver(0, 0, *vector, angles="xy", scale_units="xy", scale=1, color="tab:blue", label="v")
    ax.quiver(0, 0, *projected, angles="xy", scale_units="xy", scale=1, color="tab:green", label="P(v)")
    ax.plot([vector[0], projected[0]], [vector[1], projected[1]], "k--", label="removed component")
    ax.set_aspect("equal")
    ax.set_xlim(-1, 4)
    ax.set_ylim(-1, 4)
    ax.grid(alpha=0.25)
    ax.set_title("A projection operator is idempotent: P² = P")
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

