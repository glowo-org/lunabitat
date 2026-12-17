# The two steps written as the rows of B: alpha and beta solve the transposed system. The recipe
# follows from them.
def coordinates(b1, b2, d):
    det = b1[0] * b2[1] - b1[1] * b2[0]
    return [(d[0] * b2[1] - d[1] * b2[0]) / det, (b1[0] * d[1] - b1[1] * d[0]) / det]


def answer(p):
    o, b1, b2, b3, q, t = p["o"], p["b1"], p["b2"], p["b3"], p["q"], p["t"]
    dep = coordinates([b1[0], b2[0]], [b1[1], b2[1]], b3)
    c = coordinates(b1, b2, [q[0] - o[0], q[1] - o[1]])
    return {"dep": dep, "recipe": [c[0] - t * dep[0], c[1] - t * dep[1], t]}
