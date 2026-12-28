"""The chance that all n pictures are good."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": c**n}
