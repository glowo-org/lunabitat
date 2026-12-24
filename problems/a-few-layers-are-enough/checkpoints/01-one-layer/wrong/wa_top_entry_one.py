# The split with the top entry of c equal to 1: the stripes are the top row as it stands, and c is
# each row's light compared with the top row. The product is the patch, but the page fixed another
# top entry.
from fractions import Fraction


def answer(p):
    A = p["stripes"]["A"]
    return {"col": [float(Fraction(A[i][0], A[0][0])) for i in range(3)], "row": [[float(v) for v in A[0]]]}
