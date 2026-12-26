"""The score of now minus the score that is wanted: the turn goes the wrong way."""
import math


def answer(p):
    target, x = (1 if p["answer"] == "yes" else 0), p["x"]
    now, goal = p["now"][0] / p["now"][1], p["goal"][0] / p["goal"][1]
    before, after = now / (1 - now), goal / (1 - goal)  # the odds
    return {"dL": (now - target) * x, "dw": math.log(before / after) / x}
