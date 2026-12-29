"""Show how two vectors generate a span in the plane."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    u = np.array([1.0, 0.4])
    v = np.array([-0.3, 1.0])
    coefficients = np.linspace(-3, 3, 13)
    points = np.array([a * u + b * v for a in coefficients for b in coefficients])

    print("u =", u)
    print("v =", v)
    print("Example: 2u - 1.5v =", 2 * u - 1.5 * v)
    print("The determinant is", np.linalg.det(np.column_stack((u, v))))
    print("Non-zero determinant means u and v span all of R^2.")

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.scatter(points[:, 0], points[:, 1], s=18, alpha=0.65, label="au + bv")
    ax.quiver(0, 0, *u, angles="xy", scale_units="xy", scale=1, color="tab:blue", label="u")
    ax.quiver(0, 0, *v, angles="xy", scale_units="xy", scale=1, color="tab:orange", label="v")
    ax.axhline(0, color="0.4", linewidth=0.8)
    ax.axvline(0, color="0.4", linewidth=0.8)
    ax.set_aspect("equal")
    ax.set_title("Linear combinations and span")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

