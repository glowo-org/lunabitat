"""Takes the win as a proof: surely the better machine, so the next pull pays as often as that one does."""


def answer(p):
    return {"good": 1.0, "again": p["better"]}
