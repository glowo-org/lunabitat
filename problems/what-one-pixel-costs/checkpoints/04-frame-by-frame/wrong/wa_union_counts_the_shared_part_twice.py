"""Takes the two areas together, 2wh, for what the boxes cover, so the bottom does not change."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    shared, both, loss = a * b, 2 * w * h - a * b, u * b + v * a
    return {"parts": [100 * loss / (2 * w * h), 0.0]}
