def answer(p):
    a, b, wins = p["better"], p["worse"], sum(p["run"])
    losses = len(p["run"]) - wins
    x, y = a**wins * (1 - a) ** losses, b**wins * (1 - b) ** losses
    good = x / (x + y)                                  # A is the better one; otherwise B is
    return {"tried": good * a + (1 - good) * b, "other": (1 - good) * a + good * b}
