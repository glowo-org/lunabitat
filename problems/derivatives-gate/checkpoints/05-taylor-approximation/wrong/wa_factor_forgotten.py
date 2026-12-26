"""The slope of w^3 is taken as w^2, without the factor 3."""
import math


def answer(p):
    A, B, C, D, w, e = (p[k] for k in ("A", "B", "C", "D", "w0", "step"))
    loss, slope, bend = (p["N"] + C * w + B * w**2 + A * w**3) / D, (C + 2 * B * w + 3 * A * w**2) / D, (2 * B + 6 * A * w) / D
    slope, bend = (C + 2 * B * w + A * w**2) / D, (2 * B + 2 * A * w) / D
    line = loss + slope * e
    return {"line": line, "par": line + bend * e**2 / 2, "reach": math.sqrt(2 * p["limit"] / abs(bend))}
