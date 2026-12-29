"""Changes only the pixels that do the most together."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / max(abs(s) * n for s, n in groups)}
