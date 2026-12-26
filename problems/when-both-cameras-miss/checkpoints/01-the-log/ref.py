def answer(p):
    n, a, b, both = (p["log"][k] for k in ("n", "a", "b", "both"))
    return {"given": both / a, "expected": a * b / n}
