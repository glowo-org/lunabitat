import math


def eigen(C):
    (a, b), (_, c) = C
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    out = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a
        size = math.hypot(x, y)
        out.append((lam, [x / size, y / size]))
    return out


# The root of the inverse taken entry by entry, each with the sign of its entry, as if the root of
# a matrix were the roots of its numbers.
def answer(p):
    (l1, q1), (l2, q2) = eigen(p["C"])
    (a, b), (_, c) = p["C"]
    det = a * c - b * b
    root = lambda v: math.copysign(math.sqrt(abs(v)), v)
    W = [[root(c / det), root(-b / det)], [root(-b / det), root(a / det)]]
    out = {"W": W}
    for name in ("a", "b"):
        d = [p[name][0] - p["mu"][0], p[name][1] - p["mu"][1]]
        out["z" + name] = [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)]
    return out
