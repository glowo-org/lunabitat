"""Works out what each pull says on its own, and takes the mean."""


def answer(p):
    a, b = p["better"], p["worse"]
    each = [a / (a + b) if paid else (1 - a) / (2 - a - b) for paid in p["run"]]
    return {"good": sum(each) / len(each)}
