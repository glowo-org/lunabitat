# lambda subtracted from all four entries, not only from the diagonal: the determinant is then
# (a - lambda)(d - lambda) - (b - lambda)(c - lambda) = (ad - bc) - (a + d - b - c) lambda. The squares
# cancel, and one root is left, typed twice.


def answer(p):
    (a, b), (c, d) = p["A"]
    slope, det = a + d - b - c, a * d - b * c
    return {"poly": [-slope, det], "lams": [det / slope, det / slope]}
