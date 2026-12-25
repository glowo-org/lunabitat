import math

unit = lambda v: [v[0] / math.hypot(*v), v[1] / math.hypot(*v)]
product = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
transpose = lambda M: [[M[0][0], M[1][0]], [M[0][1], M[1][1]]]


def answer(p):
    """The slip: the matrices in the order in which the steps are told, V S U^T. That is the transpose of B."""
    st = p["steps"]
    v1, v2, u1, u2 = (unit(st[k]) for k in ("v1", "v2", "u1", "u2"))
    U, V = [[u1[0], u2[0]], [u1[1], u2[1]]], [[v1[0], v2[0]], [v1[1], v2[1]]]
    S = [[st["sigma"][0], 0], [0, st["sigma"][1]]]
    return {"B": product(V, product(S, transpose(U)))}
