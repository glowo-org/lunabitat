# The product taken with the rows in place of the columns: x1 times the first row plus x2 times the
# second, which is A^T x. Neither product is a multiple of its arrow then; the factor given is the
# ratio of the first entries for u.
from fractions import Fraction


def answer(p):
    A, u, w = p["A"], p["u"], p["w"]

    def by_rows(x):
        return [x[0] * A[0][0] + x[1] * A[1][0], x[0] * A[0][1] + x[1] * A[1][1]]

    Au, Aw = by_rows(u), by_rows(w)
    return {"Au": Au, "Aw": Aw, "lam": float(Fraction(Au[0], u[0]))}
