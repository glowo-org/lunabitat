"""Takes the two pixels of the steps before out of the table."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    own = abs(groups[0][0]) + abs(groups[1][0])
    return {"limit": z / (sum(abs(s) * n for s, n in groups) - own)}
