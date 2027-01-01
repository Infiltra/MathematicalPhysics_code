"""The even rotations form a subgroup of C4."""
def compose(a, b, order=4):
    return (a + b) % order

def main():
    subgroup = {0, 2}
    closed = all(compose(a, b) in subgroup for a in subgroup for b in subgroup)
    inverses = all((-a) % 4 in subgroup for a in subgroup)
    print("H={0,2} closed:", closed)
    print("H contains inverses:", inverses)

if __name__ == "__main__":
    main()
