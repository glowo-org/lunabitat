"""`good` is right, but "again" is read as both pulls of the better machine paying."""


def answer(p):
    return {"good": p["better"] / (p["better"] + p["worse"]), "again": p["better"] ** 2}
