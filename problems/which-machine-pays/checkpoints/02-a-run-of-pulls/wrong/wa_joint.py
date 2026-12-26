"""Never divides by the probability of the run."""


def answer(p):
    a, wins = p["better"], sum(p["run"])
    return {"good": a**wins * (1 - a) ** (len(p["run"]) - wins) / 2}
