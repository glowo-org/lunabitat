# The diagonal entries read as the eigenvalues, as if the matrix were triangular: the polynomial is
# (a - lambda)(d - lambda), without the product bc.


def answer(p):
    (a, b), (c, d) = p["A"]
    return {"poly": [-(a + d), a * d], "lams": [a, d]}
