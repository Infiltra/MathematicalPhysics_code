"""Scaling symmetry of the algebraic equation xy=1."""
def scale_solution(x, parameter):
    return parameter * x, 1 / (parameter * x)

def main():
    x, y = scale_solution(2.0, 3.0)
    print("Scaled solution:", (x, y))
    print("Invariant xy:", x * y)

if __name__ == "__main__":
    main()
