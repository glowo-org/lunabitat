"""`good` is right, but the next pull is worked out as if both machines were still equally likely."""


def answer(p):
    a, b = p["better"], p["worse"]
    return {"good": a / (a + b), "again": (a + b) / 2}
