import itertools


def solve(causes, chance, seen, ask):
    fits = asked = 0.0
    for world in itertools.product((0, 1), repeat=len(causes)):
        if any(s >= 0 and s != value for s, value in zip(seen, world)):
            continue
        p = 1.0
        for i, (a, b) in enumerate(causes):
            true = chance[i, world[a], world[b]]  # -1, "no cause", is Python's index of the last thing
            p *= true if world[i] else 1 - true
        fits += p
        asked += p * world[ask]
    return asked / fits if fits else 0.0
