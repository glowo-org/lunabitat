def answer(p):
    """E(d) = d^T M d = a u^2 + 2 b u v + c v^2 for the symmetric M = [[a, b], [b, c]]. The shifts
    (1, 0) and (0, 1) measure a and c; at (1, 1) the form is a + 2b + c, so b is half of what is
    left of that value. The fourth shift is then put into the form."""
    a, c = p["E10"], p["E01"]
    b = (p["E11"] - a - c) / 2
    u, v = p["d4"]
    return {"M": [[a, b], [b, c]], "E": a * u * u + 2 * b * u * v + c * v * v}
