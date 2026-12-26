"""The true loss after the step, from the formula, for both."""
import math


def answer(p):
    A, B, C, D, w, e = (p[k] for k in ("A", "B", "C", "D", "w0", "step"))
    loss, slope, bend = (p["N"] + C * w + B * w**2 + A * w**3) / D, (C + 2 * B * w + 3 * A * w**2) / D, (2 * B + 6 * A * w) / D
    line = (p["N"] + C * (w + e) + B * (w + e) ** 2 + A * (w + e) ** 3) / D
    return {"line": line, "par": line, "reach": math.sqrt(2 * p["limit"] / abs(bend))}
