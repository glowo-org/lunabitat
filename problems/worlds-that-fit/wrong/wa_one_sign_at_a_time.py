import itertools


def given(causes, chance, seen, ask):
    fits = asked = 0.0
    for world in itertools.product((0, 1), repeat=len(causes)):
        if any(s >= 0 and s != value for s, value in zip(seen, world)):
            continue
        p = 1.0
        for i, (a, b) in enumerate(causes):
            true = chance[i, world[a] if a >= 0 else 0, world[b] if b >= 0 else 0]
            p *= true if world[i] else 1 - true
        fits += p
        asked += p * world[ask]
    return min(max(asked / fits, 1e-12), 1 - 1e-12)


def solve(causes, chance, seen, ask):
    # Bayes' rule for each seen thing alone, and the factors multiplied, as if the signs were independent once the
    # asked thing is known
    odds = lambda q: q / (1 - q)
    nothing = [-1] * len(seen)
    start = result = odds(given(causes, chance, nothing, ask))
    for i, s in enumerate(seen):
        if s >= 0:
            one = nothing.copy()
            one[i] = s
            result *= odds(given(causes, chance, one, ask)) / start
    return result / (1 + result)
