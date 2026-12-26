"""The step on which the line changes by the limit, not the one on which line and parabola are so far apart."""


def answer(p):
    A, B, C, D, w, e = (p[k] for k in ("A", "B", "C", "D", "w0", "step"))
    loss, slope, bend = (p["N"] + C * w + B * w**2 + A * w**3) / D, (C + 2 * B * w + 3 * A * w**2) / D, (2 * B + 6 * A * w) / D
    line = loss + slope * e
    return {"line": line, "par": line + bend * e**2 / 2, "reach": p["limit"] / abs(slope)}
