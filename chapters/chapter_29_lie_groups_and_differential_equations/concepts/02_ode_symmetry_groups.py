"""Translation symmetry of the autonomous ODE y'=y."""
import numpy as np

def solution(time, shift=0.0):
    return np.exp(time + shift)

def main():
    t = np.linspace(0, 1, 100)
    residual = np.gradient(solution(t, 0.4), t) - solution(t, 0.4)
    print("ODE symmetry residual:", np.max(abs(residual[2:-2])))
    print("Time translation changes the integration constant only.")

if __name__ == "__main__":
    main()
