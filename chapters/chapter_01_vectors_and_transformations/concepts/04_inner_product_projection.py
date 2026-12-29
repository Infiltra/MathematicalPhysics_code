"""Explore inner products, angles, and orthogonal projection."""

import numpy as np
import matplotlib.pyplot as plt


def project(vector, direction):
    direction = np.asarray(direction, dtype=float)
    return np.dot(vector, direction) / np.dot(direction, direction) * direction


def main():
    vector = np.array([3.0, 2.0])
    direction = np.array([4.0, 1.0])
    projection = project(vector, direction)
    residual = vector - projection
    cosine = np.dot(vector, direction) / (np.linalg.norm(vector) * np.linalg.norm(direction))
    angle = np.degrees(np.arccos(np.clip(cosine, -1, 1)))

    print("<v, d>         =", np.dot(vector, direction))
    print("||v||           =", np.linalg.norm(vector))
    print("projection      =", projection)
    print("residual        =", residual)
    print("residual dot d  =", np.dot(residual, direction))
    print("angle            =", f"{angle:.2f} degrees")

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.quiver(0, 0, *direction, angles="xy", scale_units="xy", scale=1, color="tab:orange", label="direction d")
    ax.quiver(0, 0, *vector, angles="xy", scale_units="xy", scale=1, color="tab:blue", label="vector v")
    ax.quiver(0, 0, *projection, angles="xy", scale_units="xy", scale=1, color="tab:green", label="projection")
    ax.quiver(*projection, *residual, angles="xy", scale_units="xy", scale=1, color="tab:red", label="residual")
    ax.plot([vector[0], projection[0]], [vector[1], projection[1]], "k--", alpha=0.5)
    ax.axhline(0, color="0.4", linewidth=0.8)
    ax.axvline(0, color="0.4", linewidth=0.8)
    ax.set_aspect("equal")
    ax.set_xlim(-1, 5)
    ax.set_ylim(-1, 4)
    ax.set_title("Inner product and orthogonal projection")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

