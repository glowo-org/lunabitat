"""Looks for the grey that becomes k on the screen, f(x) = k, instead of the grey of slope k."""
import math


def answer(p):
    a = p["a"]
    left = (1 + a) ** 2 - 4 * a * p["k"]
    return {"xk": ((1 + a) - math.sqrt(left)) / (2 * a) if left >= 0 else 1.0}  # no grey gets that light: white
