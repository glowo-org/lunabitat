"""One pixel of each kind."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / sum(abs(s) for s, _ in groups)}
