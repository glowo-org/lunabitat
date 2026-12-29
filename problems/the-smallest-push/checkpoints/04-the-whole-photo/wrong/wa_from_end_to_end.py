"""Counts the way from the darkest to the lightest allowed grey, twice the limit, as the change."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / sum(abs(s) * n for s, n in groups) / 2}
