"""Every pixel that matters counts the same."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / sum(n for _, n in groups)}
