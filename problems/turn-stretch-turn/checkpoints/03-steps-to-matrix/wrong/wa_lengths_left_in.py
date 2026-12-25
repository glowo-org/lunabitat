product = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
transpose = lambda M: [[M[0][0], M[1][0]], [M[0][1], M[1][1]]]


def answer(p):
    """The slip: the whole vectors under the roots multiplied, and the two roots in front forgotten."""
    st = p["steps"]
    U = [[st["u1"][0], st["u2"][0]], [st["u1"][1], st["u2"][1]]]
    V = [[st["v1"][0], st["v2"][0]], [st["v1"][1], st["v2"][1]]]
    S = [[st["sigma"][0], 0], [0, st["sigma"][1]]]
    return {"B": product(U, product(S, transpose(V)))}
