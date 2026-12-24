# The two factors exchanged: the stripes typed as the column (scaled to the fixed top entry) and the
# light on the rows typed as the row. That is the split of the transposed patch.
from fractions import Fraction


def answer(p):
    A, top = p["stripes"]["A"], p["stripes"]["top"]
    c = [Fraction(top * v, A[0][0]) for v in A[0]]
    r = [Fraction(A[i][0], top) for i in range(3)]
    return {"col": [float(v) for v in c], "row": [[float(v) for v in r]]}
