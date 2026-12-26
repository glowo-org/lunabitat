"""The line keeps the slope of w0. The parabola adds half of the slope of the slope, times the step squared; this part reaches the
limit at the root of twice the limit over the slope of the slope."""
import math


def answer(p):
    A, B, C, D, w, e = (p[k] for k in ("A", "B", "C", "D", "w0", "step"))
    loss, slope, bend = (p["N"] + C * w + B * w**2 + A * w**3) / D, (C + 2 * B * w + 3 * A * w**2) / D, (2 * B + 6 * A * w) / D
    line = loss + slope * e
    return {"line": line, "par": line + bend * e**2 / 2, "reach": math.sqrt(2 * p["limit"] / abs(bend))}
