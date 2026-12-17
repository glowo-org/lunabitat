# alpha and beta read as projections, b_i . b3 / (b_i . b_i), and the recipe worked out with them.
def coordinates(b1, b2, d):
    det = b1[0] * b2[1] - b1[1] * b2[0]
    return [(d[0] * b2[1] - d[1] * b2[0]) / det, (b1[0] * d[1] - b1[1] * d[0]) / det]


def answer(p):
    o, b1, b2, b3, q, t = p["o"], p["b1"], p["b2"], p["b3"], p["q"], p["t"]
    dep = [(b[0] * b3[0] + b[1] * b3[1]) / (b[0] * b[0] + b[1] * b[1]) for b in (b1, b2)]
    c = coordinates(b1, b2, [q[0] - o[0], q[1] - o[1]])
    return {"dep": dep, "recipe": [c[0] - t * dep[0], c[1] - t * dep[1], t]}
