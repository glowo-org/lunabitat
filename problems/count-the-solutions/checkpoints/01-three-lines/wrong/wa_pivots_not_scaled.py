# Zeros above and below every pivot, but no row is ever divided by its pivot: the pivots stay as
# elimination made them, not 1.
from fractions import Fraction


def answer(p):
    G = [[Fraction(v) for v in row] for row in p["A"]]
    m, n = len(G), len(G[0])
    r = 0
    for c in range(n):
        if r == m:
            break
        i = next((i for i in range(r, m) if G[i][c] != 0), None)
        if i is None:
            continue
        G[r], G[i] = G[i], G[r]
        for i in range(m):
            if i != r:
                l = G[i][c] / G[r][c]
                G[i] = [x - l * y for x, y in zip(G[i], G[r])]
        r += 1
    return {"R": [[float(v) for v in row] for row in G]}
