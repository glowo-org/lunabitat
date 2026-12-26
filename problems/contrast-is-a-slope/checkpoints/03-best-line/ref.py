def answer(p):
    a, x = p["a"], p["x1"]
    m = 1 + a * (1 - 2 * x)  # the slope at x1
    b = x + a * x * (1 - x) - m * x  # the line passes through the point of the curve
    return {"line": [m, b]}
