# A red card gives +1 point. A black card gives -1 point. Expected value of the game.


def V(r, b, lookup=None):
    if lookup is None:
        lookup = {}

    if r == 0:
        return 0

    if b == 0 and r > 0:
        return r

    key = (r, b)
    if key not in lookup:
        p_r = r / (r + b)
        p_b = b / (r + b)
        f = p_r * (1 + V(r - 1, b, lookup)) + p_b * (V(r, b - 1, lookup) - 1)
        lookup[key] = max(0, f)
    return lookup[key]


def main():
    N = 52  # number of cards in the deck

    r = b = N // 2
    res = V(r, b)
    print(res)


if __name__ == "__main__":
    main()
