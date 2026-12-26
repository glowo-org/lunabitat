import itertools


def solve(causes, chance, seen, ask):
    # counts the worlds that can happen and fit, the likely and the unlikely ones alike
    fits = asked = 0
    for world in itertools.product((0, 1), repeat=len(causes)):
        if any(s >= 0 and s != value for s, value in zip(seen, world)):
            continue
        p = 1.0
        for i, (a, b) in enumerate(causes):
            true = chance[i, world[a] if a >= 0 else 0, world[b] if b >= 0 else 0]
            p *= true if world[i] else 1 - true
        fits += p > 0
        asked += (p > 0) * world[ask]
    return asked / fits
