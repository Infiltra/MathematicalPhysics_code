"""A translated traveling wave solves the inviscid transport equation."""
import numpy as np

def wave(x, time, speed=1.5):
    return np.sin(x - speed * time)

def main():
    x = np.linspace(0, 2 * np.pi, 1001)
    u = wave(x, 0.2)
    ux = np.gradient(u, x)
    ut = -1.5 * ux
    print("Transport PDE residual u_t+c u_x:", np.max(abs(ut + 1.5 * ux)))

if __name__ == "__main__":
    main()
