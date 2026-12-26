"""The logarithms of the probabilities, not of the odds."""
import math


def answer(p):
    target, x = (1 if p["answer"] == "yes" else 0), p["x"]
    now, goal = p["now"][0] / p["now"][1], p["goal"][0] / p["goal"][1]
    return {"dL": (now - target) * x, "dw": math.log(goal / now) / x}
