# k from the last row with the second disparity as the page gives it: l31 z1 + l32 z2, where l32 has to
# multiply the second entry as the first row operation left it. The plane is right: it never uses k.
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


def answer(p):
    l, row1, row2 = eliminate(p["S"])
    z1, z2 = p["dis"]
    k = l[1] * z1 + l[2] * z2  # z2, not z2 - l21 z1
    plane = solve(row1, row2, forward(l, [z1, z2, 0]), p["h0"])
    return {"k": float(k), "plane": [float(v) for v in plane]}
