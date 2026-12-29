"""The fraction turned round."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": sum(abs(s) * n for s, n in groups) / z}
