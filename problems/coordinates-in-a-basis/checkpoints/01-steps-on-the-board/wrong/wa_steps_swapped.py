# The two steps mixed up: the first coordinate counted along b2 and the second along b1, both ways.
def answer(p):
    o, b1, b2, at, q = p["o"], p["b1"], p["b2"], p["at"], p["q"]
    d = [q[0] - o[0], q[1] - o[1]]
    det = b1[0] * b2[1] - b1[1] * b2[0]
    c = [(d[0] * b2[1] - d[1] * b2[0]) / det, (b1[0] * d[1] - b1[1] * d[0]) / det]
    return {"pixel": [o[k] + at[1] * b1[k] + at[0] * b2[k] for k in (0, 1)], "c": [c[1], c[0]]}
