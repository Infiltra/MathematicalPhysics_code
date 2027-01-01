"""Compute 2F1 from its defining power series."""
import math

def hypergeometric_2f1(a: float, b: float, c: float, z: float, terms: int = 40) -> float:
    value, coefficient = 0.0, 1.0
    for n in range(terms):
        if n:
            coefficient *= (a + n - 1) * (b + n - 1) / ((c + n - 1) * n)
        value += coefficient * z**n
    return value

def main() -> None:
    value = hypergeometric_2f1(1.0, 1.0, 2.0, 0.3)
    print("2F1(1,1;2;0.3):", value)
    print("Closed form:", -math.log(0.7) / 0.3)

if __name__ == "__main__":
    main()
