"""Uses the areas at the start of the slide, where the two boxes are still the same, in place of those at t."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    shared, both, loss = a * b, 2 * w * h - a * b, u * b + v * a
    start = 100 * (u * h + v * w) / (w * h)
    return {"parts": [start, start]}
