import itertools


def solve(causes, chance, seen, ask):
    fits = asked = 0.0
    for world in itertools.product((0, 1), repeat=len(causes)):
        if any(s == 1 and value == 0 for s, value in zip(seen, world)):
            continue  # only what was seen to be true counts; a sign that did not come is a sign too
        p = 1.0
        for i, (a, b) in enumerate(causes):
            true = chance[i, world[a] if a >= 0 else 0, world[b] if b >= 0 else 0]
            p *= true if world[i] else 1 - true
        fits += p
        asked += p * world[ask]
    return asked / fits
