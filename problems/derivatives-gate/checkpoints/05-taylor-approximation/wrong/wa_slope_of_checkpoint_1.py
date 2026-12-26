"""The slope of the batch from checkpoint 1 is used for the line, not the slope of this curve."""
import math


def answer(p):
    A, B, C, D, w, e = (p[k] for k in ("A", "B", "C", "D", "w0", "step"))
    loss, bend = (p["N"] + C * w + B * w**2 + A * w**3) / D, (2 * B + 6 * A * w) / D
    left, _, right = p["measured"]
    line = loss + (right - left) / (2 * p["s"]) * e
    return {"line": line, "par": line + bend * e**2 / 2, "reach": math.sqrt(2 * p["limit"] / abs(bend))}
