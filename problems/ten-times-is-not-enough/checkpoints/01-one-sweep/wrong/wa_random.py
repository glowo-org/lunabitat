import random


def solve():
    # Mistake: no idea behind it, just weak pixels strewn at random. About 3 such maps in 100 break the program.
    pick = random.Random(0).sample(range(144), 9)
    cells = ["."] * 144
    for p in pick:
        cells[p] = "o"
    cells[pick[0]] = "#"
    return ["".join(cells[12 * y : 12 * y + 12]) for y in range(12)]
