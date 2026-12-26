"""The slope of the logarithm without the slope of the sigmoid."""
import math


def answer(p):
    target, x = (1 if p["answer"] == "yes" else 0), p["x"]
    now, goal = p["now"][0] / p["now"][1], p["goal"][0] / p["goal"][1]
    before, after = now / (1 - now), goal / (1 - goal)  # the odds
    return {"dL": (-1 / now if target else 1 / (1 - now)) * x, "dw": math.log(after / before) / x}
