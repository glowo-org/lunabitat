"""`tried` is right, and stands for the other machine too, as if both had been pulled."""


def answer(p):
    a, b, wins = p["better"], p["worse"], sum(p["run"])
    losses = len(p["run"]) - wins
    x, y = a**wins * (1 - a) ** losses, b**wins * (1 - b) ** losses
    good = x / (x + y)
    return {"tried": good * a + (1 - good) * b, "other": good * a + (1 - good) * b}
