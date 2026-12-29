"""The chance that this picture is good, whatever the ones before it were."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": c}
