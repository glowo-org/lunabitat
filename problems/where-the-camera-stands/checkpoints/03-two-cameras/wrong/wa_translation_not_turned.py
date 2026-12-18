# R2 (R1^T X1 - t1) + t2: back out of camera 1 with the translation taken off after the rotation is
# undone, as if t1 were measured along the axes of the body. It is measured along the axes of camera 1,
# so it has to come off first: R1^T (X1 - t1). The mistake of checkpoint 2, one level up. (R12 is right.)
from fractions import Fraction


def times(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def parts(p):
    """R1, t1, R2, t2 and the point X1: the camera `aligned` has the rotation S, the other N / den."""
    pair = p["pair"]
    slanted = [[Fraction(x, pair["den"]) for x in row] for row in pair["N"]]
    R1, R2 = (pair["S"], slanted) if pair["aligned"] == 1 else (slanted, pair["S"])
    return R1, pair["t1"], R2, pair["t2"], pair["X1"]


def floats(v):
    return [floats(r) for r in v] if isinstance(v, list) else float(v)


def add(u, v):
    return [a + b for a, b in zip(u, v)]


def sub(u, v):
    return [a - b for a, b in zip(u, v)]


def answer(p):
    R1, t1, R2, t2, X1 = parts(p)
    R12 = times(R2, transpose(R1))
    X = sub(apply(transpose(R1), X1), t1)
    return {"R12": floats(R12), "X2": floats(add(apply(R2, X), t2))}
