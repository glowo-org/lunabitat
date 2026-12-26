"""Both answers are for the score, not for the weight: the feature is left out."""
import math


def answer(p):
    target, x = (1 if p["answer"] == "yes" else 0), p["x"]
    now, goal = p["now"][0] / p["now"][1], p["goal"][0] / p["goal"][1]
    before, after = now / (1 - now), goal / (1 - goal)  # the odds
    return {"dL": now - target, "dw": math.log(after / before)}
