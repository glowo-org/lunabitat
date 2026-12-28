"""Every mask hides exactly the average number of words."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    k = n * c
    return {"no_clue": (2 * k * (k - 1) + k * (k - 1) * (k - 2)) / (n * (n - 1))}
