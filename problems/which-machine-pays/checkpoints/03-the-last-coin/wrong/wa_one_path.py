"""Each machine pays only if it is the better one."""


def answer(p):
    a, b, wins = p["better"], p["worse"], sum(p["run"])
    losses = len(p["run"]) - wins
    x, y = a**wins * (1 - a) ** losses, b**wins * (1 - b) ** losses
    good = x / (x + y)
    return {"tried": good * a, "other": (1 - good) * a}
