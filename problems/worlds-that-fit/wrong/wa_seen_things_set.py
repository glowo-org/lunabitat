import numpy as np


def solve(causes, chance, seen, ask):
    # plays the story with the seen things fixed at their values: they pass this on to what depends on them,
    # but no cause notices, because no round is thrown away
    rng = np.random.default_rng(0)
    n, rounds = len(causes), 300_000
    x = np.zeros((n + 1, rounds), int)  # the last row stays 0: the cause that is not there
    for i, (a, b) in enumerate(causes):
        x[i] = seen[i] if seen[i] >= 0 else rng.random(rounds) < chance[i, x[a], x[b]]
    return x[ask].mean()
