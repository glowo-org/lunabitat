import math


def unit(v):
    return [v[0] / math.hypot(*v), v[1] / math.hypot(*v)]


def product(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def matrices(p):
    """U and V with the unit vectors as their columns, and the stretch between them."""
    st = p["steps"]
    v1, v2, u1, u2 = (unit(st[k]) for k in ("v1", "v2", "u1", "u2"))
    U = [[u1[0], u2[0]], [u1[1], u2[1]]]
    V = [[v1[0], v2[0]], [v1[1], v2[1]]]
    S = [[st["sigma"][0], 0], [0, st["sigma"][1]]]
    return U, S, V


def transpose(M):
    return [[M[0][0], M[1][0]], [M[0][1], M[1][1]]]


def answer(p):
    """The first step is V^T (it takes v_1 to e_1 and v_2 to e_2), the stretch is the diagonal matrix,
    the last step is U; the first step stands next to x: B = U S V^T."""
    U, S, V = matrices(p)
    return {"B": product(U, product(S, transpose(V)))}
