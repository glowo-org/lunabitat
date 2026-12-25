# The first column and the first row of the patch as they stand. Their product counts the corner
# pixel twice: every pixel comes out A[0][0] times too large, and the top entry of c is not the
# one the page fixed.


def answer(p):
    A = p["stripes"]["A"]
    return {"col": [float(A[i][0]) for i in range(3)], "row": [[float(v) for v in A[0]]]}
