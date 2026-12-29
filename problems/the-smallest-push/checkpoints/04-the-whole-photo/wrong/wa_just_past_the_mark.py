"""Off by a little more than the form allows."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / sum(abs(s) * n for s, n in groups) + 1.5e-5}
