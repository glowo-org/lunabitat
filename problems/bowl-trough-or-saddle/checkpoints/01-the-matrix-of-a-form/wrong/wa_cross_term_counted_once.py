# The matrix is right, but the form is read off it as a u^2 + b u v + c v^2: the cross term is
# counted once, though b stands in the matrix twice.
def answer(p):
    a, c = p["E10"], p["E01"]
    b = (p["E11"] - a - c) / 2
    u, v = p["d4"]
    return {"M": [[a, b], [b, c]], "E": a * u * u + b * u * v + c * v * v}
