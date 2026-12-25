# The whole factor of the cross term goes into each off-diagonal entry: b = E(1, 1) - a - c instead
# of half of it. The matrix then counts the cross term twice, and so does the error it predicts.
def answer(p):
    a, c = p["E10"], p["E01"]
    b = p["E11"] - a - c
    u, v = p["d4"]
    return {"M": [[a, b], [b, c]], "E": a * u * u + 2 * b * u * v + c * v * v}
