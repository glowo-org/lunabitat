from fractions import Fraction


def answer(p):
    """A = c r^T with the top entry of c given: r is the top row over that entry, and every entry of
    c is the light of its row, read off the first column."""
    A, top = p["stripes"]["A"], p["stripes"]["top"]
    c = [Fraction(top * A[i][0], A[0][0]) for i in range(3)]
    r = [Fraction(v, top) for v in A[0]]
    return {"col": [float(v) for v in c], "row": [[float(v) for v in r]]}
