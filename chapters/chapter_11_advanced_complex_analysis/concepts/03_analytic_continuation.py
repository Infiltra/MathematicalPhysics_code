"""Compare a power series with its analytic continuation."""
def geometric_partial(z, terms):
    return sum(z**n for n in range(terms))

def main():
    z = 0.8
    exact = 1 / (1 - z)
    partial = geometric_partial(z, 30)
    print("Partial series:", partial)
    print("Continuation:", exact)
    print("Error:", abs(partial - exact))

if __name__ == "__main__":
    main()

