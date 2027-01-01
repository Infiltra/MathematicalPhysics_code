"""Compute 1F1 from its defining power series."""
def confluent_1f1(a: float, c: float, z: float, terms: int = 40) -> float:
    value, coefficient = 0.0, 1.0
    for n in range(terms):
        if n:
            coefficient *= (a + n - 1) / ((c + n - 1) * n)
        value += coefficient * z**n
    return value

def main() -> None:
    print("1F1(1;2;0.4):", confluent_1f1(1.0, 2.0, 0.4))
    print("Closed form:", (2.718281828459045**0.4 - 1) / 0.4)

if __name__ == "__main__":
    main()
