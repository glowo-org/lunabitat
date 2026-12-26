"""The slope of the log-loss in the score is prediction minus target, and the score grows by x for each 1 of w. The score is the
logarithm of the odds, so the turn is the logarithm of how many times the odds must grow, divided by x."""
import math


def odds(f):
    return f[0] / (f[1] - f[0])  # p / (1 - p) for the fraction p = f[0] / f[1]


def answer(p):
    target = 1 if p["answer"] == "yes" else 0
    return {"dL": (p["now"][0] / p["now"][1] - target) * p["x"], "dw": math.log(odds(p["goal"]) / odds(p["now"])) / p["x"]}
