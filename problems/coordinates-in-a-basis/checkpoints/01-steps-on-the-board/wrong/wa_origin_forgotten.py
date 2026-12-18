# The origin of the board left out both ways: the pixel is at[0] b1 + at[1] b2 without o, and the
# coordinates solve B c = q, not B c = q - o.
def answer(p):
    b1, b2, at, q = p["b1"], p["b2"], p["at"], p["q"]
    det = b1[0] * b2[1] - b1[1] * b2[0]
    return {"pixel": [at[0] * b1[k] + at[1] * b2[k] for k in (0, 1)],
            "c": [(q[0] * b2[1] - q[1] * b2[0]) / det, (b1[0] * q[1] - b1[1] * q[0]) / det]}
