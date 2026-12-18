# The way to the pixel taken backwards: B c = o - q, so both coordinates come out with the wrong
# sign. The pixel is right.
def answer(p):
    o, b1, b2, at, q = p["o"], p["b1"], p["b2"], p["at"], p["q"]
    d = [o[0] - q[0], o[1] - q[1]]
    det = b1[0] * b2[1] - b1[1] * b2[0]
    return {"pixel": [o[k] + at[0] * b1[k] + at[1] * b2[k] for k in (0, 1)],
            "c": [(d[0] * b2[1] - d[1] * b2[0]) / det, (b1[0] * d[1] - b1[1] * d[0]) / det]}
