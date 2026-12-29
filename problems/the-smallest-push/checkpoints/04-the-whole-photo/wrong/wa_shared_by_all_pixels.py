"""Shares the score equally among all 1024 pixels."""


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / 1024}
