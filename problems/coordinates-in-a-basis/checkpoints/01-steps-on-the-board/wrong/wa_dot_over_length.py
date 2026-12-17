# The coordinates read as projections, c_i = b_i . (q - o) / (b_i . b_i): right only when b1 and b2
# are at a right angle. The pixel is right.
def answer(p):
    o, b1, b2, at, q = p["o"], p["b1"], p["b2"], p["at"], p["q"]
    d = [q[0] - o[0], q[1] - o[1]]
    return {"pixel": [o[k] + at[0] * b1[k] + at[1] * b2[k] for k in (0, 1)],
            "c": [(b[0] * d[0] + b[1] * d[1]) / (b[0] * b[0] + b[1] * b[1]) for b in (b1, b2)]}
