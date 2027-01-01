"""Permutation composition and parity in S3."""
def compose(p, q):
    return tuple(p[q[i] - 1] for i in range(len(p)))

def parity(permutation):
    inversions = sum(permutation[i] > permutation[j] for i in range(len(permutation)) for j in range(i + 1, len(permutation)))
    return (-1) ** inversions

def main():
    p, q = (2, 1, 3), (2, 3, 1)
    print("p∘q:", compose(p, q))
    print("Parity of p:", parity(p))

if __name__ == "__main__":
    main()
