import itertools


def solve(causes, chance, seen, ask):
    # how likely is what was seen, given that the asked thing is true: divides by the wrong whole
    both = asked = 0.0
    for world in itertools.product((0, 1), repeat=len(causes)):
        p = 1.0
        for i, (a, b) in enumerate(causes):
            true = chance[i, world[a] if a >= 0 else 0, world[b] if b >= 0 else 0]
            p *= true if world[i] else 1 - true
        if world[ask]:
            asked += p
            if all(s < 0 or s == value for s, value in zip(seen, world)):
                both += p
    return both / asked if asked else 0.0
