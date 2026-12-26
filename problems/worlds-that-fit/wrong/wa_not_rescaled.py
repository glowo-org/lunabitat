import itertools


def solve(causes, chance, seen, ask):
    # adds up the worlds that fit and in which the asked thing is true, and forgets to divide by all that fit
    total = 0.0
    for world in itertools.product((0, 1), repeat=len(causes)):
        if any(s >= 0 and s != value for s, value in zip(seen, world)):
            continue
        p = 1.0
        for i, (a, b) in enumerate(causes):
            true = chance[i, world[a] if a >= 0 else 0, world[b] if b >= 0 else 0]
            p *= true if world[i] else 1 - true
        total += p * world[ask]
    return total
