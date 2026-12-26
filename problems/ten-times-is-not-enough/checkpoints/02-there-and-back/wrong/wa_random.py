import random


def solve():
    # Mistake: a random map, as the author of the program tried 10,000 of them.
    rng = random.Random(0)
    share = rng.uniform(0.1, 0.6)
    cells = ["o" if rng.random() < share else "." for _ in range(144)]
    cells[rng.randrange(144)] = "#"
    return ["".join(cells[12 * y : 12 * y + 12]) for y in range(12)]
