"""Adds the slopes with their signs, as if all pixels got lighter together."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / abs(sum(s * n for s, n in groups))}
