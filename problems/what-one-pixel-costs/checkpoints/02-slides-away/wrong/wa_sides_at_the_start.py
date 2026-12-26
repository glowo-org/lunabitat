"""Takes strips as long as the whole box, as at the start of the slide, not as the shared part is at t."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    return {"strips": [u * h, v * w], "dI": -(u * h + v * w)}
