# The column is right, with the top entry the page fixed, but the stripes are the top row of the
# patch as it stands, not divided by that entry.
from fractions import Fraction


def answer(p):
    A, top = p["stripes"]["A"], p["stripes"]["top"]
    return {"col": [float(Fraction(top * A[i][0], A[0][0])) for i in range(3)], "row": [[float(v) for v in A[0]]]}
