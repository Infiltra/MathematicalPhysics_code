"""Compare forward Euler with the exact solution of y'=y."""
import numpy as np

def euler_solution(step: float, final_time: float = 1.0) -> float:
    y = 1.0
    for _ in range(int(round(final_time / step))):
        y += step * y
    return y

def main() -> None:
    for step in (0.1, 0.01, 0.001):
        value = euler_solution(step)
        print(f"h={step:g}: y(1)={value:.8f}, error={abs(value - np.e):.3e}")

if __name__ == "__main__":
    main()
