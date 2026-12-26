"""Decides for the likelier possibility and forgets the doubt: one machine is surely the better one."""


def answer(p):
    a, b, wins = p["better"], p["worse"], sum(p["run"])
    losses = len(p["run"]) - wins
    x, y = a**wins * (1 - a) ** losses, b**wins * (1 - b) ** losses
    good = x / (x + y)
    return {"tried": a if good > 0.5 else b, "other": b if good > 0.5 else a}
