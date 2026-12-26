"""Finds the right moments, but types the epochs in place of the losses."""


def answer(p):
    valley = p["B"] / 3 - ((p["B"] / 3) ** 2 - p["C"] / 3) ** 0.5
    return {"shorter": valley, "longer": p["T2"]}
