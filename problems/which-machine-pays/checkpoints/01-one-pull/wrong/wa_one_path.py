"""`good` is right. For the next pull, only the better machine: the other one can pay too."""


def answer(p):
    good = p["better"] / (p["better"] + p["worse"])
    return {"good": good, "again": good * p["better"]}
