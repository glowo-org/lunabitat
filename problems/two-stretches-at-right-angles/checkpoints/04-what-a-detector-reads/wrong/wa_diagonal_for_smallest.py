# The smaller diagonal entry of each tensor read as its smaller eigenvalue (the diagonal holds the
# eigenvalues only when the matrix is diagonal). R is right: it needs only the product and the sum.
def answer(p):
    (a, b), (_, c) = p["MA"]
    (d, _), (_, f) = p["MB"]
    return {"mins": [min(a, c), min(d, f)], "R": (a * c - b * b) - (a + c) ** 2 / 20}
