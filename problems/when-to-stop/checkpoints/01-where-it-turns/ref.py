"""The slope is (-C + 2 B t - 3 t^2) / D. It is 0 at two epochs, and the loss falls first: the valley is the earlier one."""


def answer(p):
    half, product = p["B"] / 3, p["C"] / 3  # t^2 - 2 half t + product = 0
    root = (half**2 - product) ** 0.5
    return {"valley": half - root, "hump": half + root}
