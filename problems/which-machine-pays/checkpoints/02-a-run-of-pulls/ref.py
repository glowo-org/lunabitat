def _exactly(chance, run):
    """The probability of exactly this run on a machine that pays with this chance."""
    out = 1.0
    for paid in run:
        out *= chance if paid else 1 - chance
    return out


def answer(p):
    x, y = _exactly(p["better"], p["run"]), _exactly(p["worse"], p["run"])
    return {"good": x / (x + y)}
