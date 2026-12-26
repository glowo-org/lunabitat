"""The change of the probability takes the place of the change of the score."""


def answer(p):
    target, x = (1 if p["answer"] == "yes" else 0), p["x"]
    now, goal = p["now"][0] / p["now"][1], p["goal"][0] / p["goal"][1]
    return {"dL": (now - target) * x, "dw": (goal - now) / x}
