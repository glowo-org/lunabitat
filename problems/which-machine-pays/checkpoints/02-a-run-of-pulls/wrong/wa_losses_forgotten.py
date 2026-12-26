"""Counts only the pulls that paid."""


def answer(p):
    a, b, wins = p["better"], p["worse"], sum(p["run"])
    return {"good": a**wins / (a**wins + b**wins)}
