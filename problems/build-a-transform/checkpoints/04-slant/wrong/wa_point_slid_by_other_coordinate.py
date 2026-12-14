# S is right, but the point slides by its other coordinate: its coordinates are put on the rows of
# S (Q^T S), as if the shear ran along the other axis.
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
    S = [[e1[0], e2[0]], [e1[1], e2[1]]]
    q = slant["point"]
    return {"S": S, "q": [q[0] * S[0][c] + q[1] * S[1][c] for c in range(2)]}
