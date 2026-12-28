"""Changes only the two pixels of the steps before."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / (abs(groups[0][0]) + abs(groups[1][0]))}
