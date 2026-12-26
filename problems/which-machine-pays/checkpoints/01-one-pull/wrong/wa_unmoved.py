"""As if the pull had said nothing: one half, and the mean of the two machines."""


def answer(p):
    return {"good": 0.5, "again": (p["better"] + p["worse"]) / 2}
