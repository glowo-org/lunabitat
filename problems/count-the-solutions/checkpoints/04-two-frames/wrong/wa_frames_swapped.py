# The two frames taken for one another: the frame whose samples a plane does fit is held to have
# no solution ("S is singular"), so its gap, 0, is reported, and the fourth sample is joined to the
# first two samples of the other frame. The null space of S is right.
from fractions import Fraction


def eliminate(S):
    """S through elimination without exchanges: the three multipliers and the first two rows of
    what is left (the third row comes out as zeros: the three pixels are on one line)."""
    S = [[Fraction(v) for v in row] for row in S]
    l21, l31 = S[1][0] / S[0][0], S[2][0] / S[0][0]
    row2 = [x - l21 * y for x, y in zip(S[1], S[0])]
    row3 = [x - l31 * y for x, y in zip(S[2], S[0])]
    return (l21, l31, row3[1] / row2[1]), S[0], row2


def forward(l, b):
    """A right-hand side through the same three row operations."""
    f2 = b[1] - l[0] * b[0]
    return [Fraction(b[0]), f2, b[2] - l[1] * b[0] - l[2] * f2]


def solve(row1, row2, f, h):
    """The first two rows solved for u and v, from the bottom up, for a chosen h."""
    v = (f[1] - row2[2] * h) / row2[1]
    return [(f[0] - row1[1] * v - row1[2] * h) / row1[0], v, Fraction(h)]


def frames(p, l):
    """The two frames taken through elimination, the one that a plane fits first: its last row
    reads 0 = 0, the other one's 0 = (its gap)."""
    fa, fb = forward(l, p["da"]), forward(l, p["db"])
    return (fa, fb) if fa[2] == 0 else (fb, fa)


def right(p):
    l, row1, row2 = eliminate(p["S"])
    fit, off = frames(p, l)
    step = solve(row1, row2, [0, 0, 0], 1)   # the null space of S: h = 1, right-hand side zero
    start = solve(row1, row2, fit, 0)        # one solution: h = 0
    q = [*p["Q"], 1]
    t = (p["dq"] - sum(a * b for a, b in zip(start, q))) / sum(a * b for a, b in zip(step, q))
    plane = [a + t * b for a, b in zip(start, step)]
    return {"gap": float(off[2]), "direction": [[float(v) for v in step]], "plane": [float(v) for v in plane]}


def answer(p):
    l, row1, row2 = eliminate(p["S"])
    fit, off = frames(p, l)
    step = solve(row1, row2, [0, 0, 0], 1)
    start = solve(row1, row2, off, 0)  # rows 1 and 2 of the frame that no plane fits
    q = [*p["Q"], 1]
    t = (p["dq"] - sum(a * b for a, b in zip(start, q))) / sum(a * b for a, b in zip(step, q))
    plane = [a + t * b for a, b in zip(start, step)]
    return {**right(p), "gap": float(fit[2]), "plane": [float(v) for v in plane]}
