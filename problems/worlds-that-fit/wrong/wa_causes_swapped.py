import itertools


def solve(causes, chance, seen, ask):
    fits = asked = 0.0
    for world in itertools.product((0, 1), repeat=len(causes)):
        if any(s >= 0 and s != value for s, value in zip(seen, world)):
            continue
        p = 1.0
        for i, (a, b) in enumerate(causes):
            # the second cause picks the row and the first the column
            true = chance[i, world[b] if b >= 0 else 0, world[a] if a >= 0 else 0]
            p *= true if world[i] else 1 - true
        fits += p
        asked += p * world[ask]
    return asked / fits if fits else 0.0
