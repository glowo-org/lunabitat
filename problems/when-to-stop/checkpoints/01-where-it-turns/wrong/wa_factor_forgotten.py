"""Takes t^2 for the slope of t^3, without the 3 in front. The rest of the slope is right."""


def answer(p):
    root = (p["B"] ** 2 - p["C"]) ** 0.5  # t^2 - 2 B t + C = 0
    return {"valley": p["B"] - root, "hump": p["B"] + root}
