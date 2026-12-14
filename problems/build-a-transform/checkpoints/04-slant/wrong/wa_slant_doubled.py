# The sign of the factor: the lean of the stroke itself (tip_x / tip_y along x), not what undoes it.
# The stroke comes out twice as far off the axis. The landing point of Q is kept right.
def columns(axis, k):
    """Where the shear along `axis` with the factor k sends e_1 and e_2."""
    return ([1, 0], [k, 1]) if axis == "x" else ([1, k], [0, 1])


def factor(slant):
    tip = slant["tip"]
    return -tip[0] / tip[1] if slant["axis"] == "x" else -tip[1] / tip[0]


def land(q, e1, e2):
    return [q[0] * e1[r] + q[1] * e2[r] for r in range(2)]


def answer(p):
    slant = p["slant"]
    e1, e2 = columns(slant["axis"], factor(slant))
    w1, w2 = columns(slant["axis"], -factor(slant))
    return {"S": [[w1[0], w2[0]], [w1[1], w2[1]]], "q": land(slant["point"], e1, e2)}
