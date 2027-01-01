"""Power-series solution of y'=y and its truncation error."""
import math

def exp_series(x: float, terms: int) -> float:
    return sum(x**n / math.factorial(n) for n in range(terms))

def main() -> None:
    value = exp_series(1.0, 12)
    print("Sum of 12 Taylor terms for exp(1):", value)
    print("Absolute error:", abs(value - math.e))

if __name__ == "__main__":
    main()
