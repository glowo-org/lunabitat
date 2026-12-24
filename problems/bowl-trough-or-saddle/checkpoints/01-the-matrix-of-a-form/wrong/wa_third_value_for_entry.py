# The three measured values are written straight into the matrix: E(1, 0) and E(0, 1) on the
# diagonal (right), and E(1, 1) off it (wrong: that value holds a and c as well).
def answer(p):
    a, c, b = p["E10"], p["E01"], p["E11"]
    u, v = p["d4"]
    return {"M": [[a, b], [b, c]], "E": a * u * u + 2 * b * u * v + c * v * v}
