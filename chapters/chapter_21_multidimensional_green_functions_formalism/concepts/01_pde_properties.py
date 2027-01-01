"""Classify PDEs using the discriminant of a second-order operator."""
def pde_type(A, B, C):
    discriminant = B * B - 4 * A * C
    return "elliptic" if discriminant < 0 else "parabolic" if discriminant == 0 else "hyperbolic"

def main():
    print("Laplace:", pde_type(1, 0, 1))
    print("Heat:", pde_type(0, 0, 1))
    print("Wave:", pde_type(1, 0, -1))

if __name__ == "__main__":
    main()
