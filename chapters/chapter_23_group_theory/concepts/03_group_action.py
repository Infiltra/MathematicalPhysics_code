"""The cyclic group acts on the vertices of a square by permutation."""
def rotate_vertex(vertex, quarter_turns):
    x, y = vertex
    for _ in range(quarter_turns % 4):
        x, y = -y, x
    return x, y

def main():
    vertex = (1, 1)
    orbit = [rotate_vertex(vertex, k) for k in range(4)]
    print("Orbit of (1,1):", orbit)

if __name__ == "__main__":
    main()
