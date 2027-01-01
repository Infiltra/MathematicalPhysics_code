"""Heat evolution by a finite sine-eigenfunction expansion."""
import numpy as np

def heat_solution(x, time, modes=12):
    return sum((2 / np.pi) * np.trapezoid(np.sin(n * np.linspace(0, np.pi, 2001)), np.linspace(0, np.pi, 2001)) * np.sin(n * x) * np.exp(-n*n*time) for n in range(1, modes + 1))

def main():
    x = np.linspace(0, np.pi, 201)
    values = heat_solution(x, 0.2)
    print("Heat expansion range at t=.2:", values.min(), values.max())

if __name__ == "__main__":
    main()
