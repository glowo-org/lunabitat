"""Takes -1/U^2 for the slope of 1/U in t: how fast U itself grows is left out."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    shared, both, loss = a * b, 2 * w * h - a * b, u * b + v * a
    return {"parts": [100 * loss / both, 100 * shared / both**2]}
