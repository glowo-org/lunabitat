# The coordinates read as projections, c_i = v_i . w / (v_i . v_i) for the basis vectors v_i and the
# fourth lamp or photo w, and the second field combined with them.
from fractions import Fraction


def basis_and_goal(p):
    """What the checkpoint solves in and for: the three lamps and the fourth lamp, or the three photos
    and the fourth photo, each photo as a vector of its four pixels."""
    if p["light"] == "forward":
        return p["lamps"], p["target"]
    flat = lambda photo: [photo[0][0], photo[0][1], photo[1][0], photo[1][1]]
    return [flat(P) for P in p["photos"]], flat(p["shot"])


def combine(p, c):
    """The second field for the coordinates c: the photo under the fourth lamp, or the fourth lamp."""
    if p["light"] == "forward":
        return [[float(sum(c[i] * p["photos"][i][r][s] for i in range(3))) for s in range(2)] for r in range(2)]
    return [float(sum(c[i] * p["lamps"][i][k] for i in range(3))) for k in range(3)]


def answer(p):
    basis, goal = basis_and_goal(p)
    c = [Fraction(sum(x * y for x, y in zip(v, goal)), sum(x * x for x in v)) for v in basis]
    return {"c": [float(v) for v in c], "out": combine(p, c)}
