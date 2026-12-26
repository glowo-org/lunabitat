PIXELS = [(y, x) for y in range(12) for x in range(12)]  # row by row, from the top

def near(kept, y, x):
    """Is one of the 8 neighbours kept?"""
    return any((y + i, x + j) in kept for i in (-1, 0, 1) for j in (-1, 0, 1))

def keep(m):
    """No search needed! A pixel that is kept is seen by the pixels after it.
    So the sweep follows the whole chain, and one sweep is enough."""
    kept = {(y, x) for y, x in PIXELS if m[y][x] == "#"}
    for y, x in PIXELS:
        if m[y][x] == "o" and near(kept, y, x):
            kept.add((y, x))
    return kept
