"""Check the Cauchy-Riemann equations for f(z)=z^2."""

import numpy as np


def main():
    x, y = 1.2, -0.7
    # z^2 = (x^2-y^2) + i(2xy)
    u_x, u_y = 2 * x, -2 * y
    v_x, v_y = 2 * y, 2 * x
    print("u_x =", u_x, "v_y =", v_y)
    print("u_y =", u_y, "-v_x =", -v_x)
    print("Cauchy-Riemann equations satisfied?", np.isclose(u_x, v_y) and np.isclose(u_y, -v_x))


if __name__ == "__main__":
    main()

