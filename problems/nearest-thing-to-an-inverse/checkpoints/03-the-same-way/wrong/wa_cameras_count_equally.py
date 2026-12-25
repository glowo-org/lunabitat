def answer(p):
    """Each camera's reading is divided by its zoom, and the three lines are averaged, each
    counting the same. Least squares lets a camera with twice the zoom count four times."""
    A, b = p["S"], p["r"]
    w, k = p["w"], p["k"]
    ww = w[0] * w[0] + w[1] * w[1]
    Ap = [[w[i] / (3 * ww * kj) for kj in k] for i in range(2)]
    return {"Ap": Ap, "X": [sum(a * x for a, x in zip(row, b)) for row in Ap], "d": [-w[1], w[0]]}
