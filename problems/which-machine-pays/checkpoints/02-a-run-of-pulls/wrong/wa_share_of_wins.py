"""Takes the share of the pulls that paid for the probability that the machine is the better one."""


def answer(p):
    return {"good": sum(p["run"]) / len(p["run"])}
