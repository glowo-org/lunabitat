def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    shared, both, loss = a * b, 2 * w * h - a * b, u * b + v * a  # what the shared area loses, the other gains
    return {"parts": [100 * loss / both, 100 * shared * loss / both**2]}
