# The matrix is right, but the error is treated as if it grew in step with the shift: u times the
# error of (1, 0) plus v times the error of (0, 1). A form is of degree two, not one.
def answer(p):
    a, c = p["E10"], p["E01"]
    b = (p["E11"] - a - c) / 2
    u, v = p["d4"]
    return {"M": [[a, b], [b, c]], "E": u * a + v * c}
