"""Keeps the true score: solves the long formula instead of counting by the slopes."""

import math


def answer(p):
    a, b, (k, q, r, _) = p["a"], p["b"], p["k"]
    ga, gb = 2 * k * a + q * b, q * a + 2 * r * b
    da = p["da"]
    # r db^2 + (gb + q da) db + (ga da + p da^2) = 0
    m, rest = gb + q * da, ga * da + k * da * da
    root = math.sqrt(m * m - 4 * r * rest)
    roots = [(-m + s * root) / (2 * r) for s in (1, -1)]
    return {"makeup": min(roots, key=lambda x: abs(x + ga * da / gb))}
