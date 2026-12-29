"""Counts only n - 2 bad pictures before the good one."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": (1 - c) ** (n - 2) * c}
