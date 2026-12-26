"""The step is made shorter in proportion to the part of the parabola, as if that part did not grow with the square."""


def answer(p):
    A, B, C, D, w, e = (p[k] for k in ("A", "B", "C", "D", "w0", "step"))
    loss, slope, bend = (p["N"] + C * w + B * w**2 + A * w**3) / D, (C + 2 * B * w + 3 * A * w**2) / D, (2 * B + 6 * A * w) / D
    line = loss + slope * e
    return {"line": line, "par": line + bend * e**2 / 2, "reach": abs(e) * p["limit"] / (abs(bend) * e**2 / 2)}
