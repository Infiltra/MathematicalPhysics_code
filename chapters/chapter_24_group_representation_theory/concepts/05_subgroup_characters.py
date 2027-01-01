"""Restrict C4 characters to its order-two subgroup."""
def main():
    character_c4 = [2, 0, -2, 0]
    restricted = [character_c4[0], character_c4[2]]
    print("C4 character:", character_c4)
    print("Restriction to H={e,r^2}:", restricted)

if __name__ == "__main__":
    main()
