"""Changes only the pixels with a negative slope."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / sum(-s * n for s, n in groups if s < 0)}
