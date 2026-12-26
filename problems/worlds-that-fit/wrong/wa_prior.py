import numpy as np


def solve(causes, chance, seen, ask):
    # plays the story and never looks at what was seen
    rng = np.random.default_rng(0)
    n, rounds = len(causes), 300_000
    x = np.zeros((n + 1, rounds), int)
    for i, (a, b) in enumerate(causes):
        x[i] = rng.random(rounds) < chance[i, x[a], x[b]]
    return x[ask].mean()
