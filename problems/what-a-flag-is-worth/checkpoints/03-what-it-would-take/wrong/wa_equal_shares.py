"""Solves h / (h + a) = want: the site has as many generated pictures as real photos."""


def answer(p):
    return {"need": 10 * p["hit"] * (100 - p["want"]) / p["want"]}
