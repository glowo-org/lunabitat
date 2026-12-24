# Only the two axes are compared: the smaller and the larger of the measured E(1, 0) and E(0, 1),
# the diagonal of M, and the axis with the smaller one as the direction. The cross term is ignored.
def answer(p):
    (a, _), (_, c) = p["M"]
    return {"dmin": [1, 0] if a < c else [0, 1], "Emin": min(a, c), "Emax": max(a, c)}
